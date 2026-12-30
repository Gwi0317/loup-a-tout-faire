# voix.py <part> <total> : dit les repliques de commandes/commande.json avec VoxCPM2 (OpenBMB, licence Apache 2.0)
import json,sys,os,time,traceback
C=json.load(open('commandes/commande.json')); part,total=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('sortie',exist_ok=True)
J=[(r,g) for r in C['repliques'] for g in range(int(r.get('prises',C.get('prises',1))))]
# repartit par duree de texte, les plus longues d'abord
J.sort(key=lambda x:-len(x[0]['texte'])); T=[0]*total; M=[]
for x in J:
    k=T.index(min(T)); T[k]+=len(x[0]['texte'])+20
    if k==part: M.append(x)
print(len(M),'prises pour cette machine sur',len(J),flush=True)
import torch,numpy as np,soundfile as sf; torch.set_num_threads(os.cpu_count()); torch.set_grad_enabled(False)
from huggingface_hub import snapshot_download
t0=time.time(); d=snapshot_download('openbmb/VoxCPM2',local_dir=os.path.expanduser('~/.cache/studio/voxcpm2')); print('modele',round(time.time()-t0),'s',sorted(os.listdir(d)),flush=True)
c=json.load(open(d+'/config.json'))
if c.get('dtype')!='float32': c['dtype']='float32'; json.dump(c,open(d+'/config.json','w'),indent=1)
from voxcpm import VoxCPM
t0=time.time(); m=VoxCPM.from_pretrained(d,load_denoiser=False,optimize=False,device='cpu'); sr=m.tts_model.sample_rate; print('charge',round(time.time()-t0),'s',sr,'Hz',flush=True)
for r,g in M:
    try:
        t0=time.time(); jeu=r.get('jeu'); jeu=jeu[g%len(jeu)] if isinstance(jeu,list) else jeu; k=dict(text=(f'({jeu})' if jeu else '')+r['texte'],cfg_value=float(r.get('cfg',C.get('cfg',2.0))),inference_timesteps=int(C.get('pas',10)),seed=int(r.get('graine',C.get('graine',7)))+g)
        if r.get('voix'):
            f=f"voix/{r['voix']}.wav"; k['reference_wav_path']=f
            if r.get('suite'): k['prompt_wav_path']=f; k['prompt_text']=open(f[:-4]+'.txt').read().strip()
        w=np.asarray(m.generate(**k),np.float32); n=f"{r['id']}_{g}"; sf.write(f'sortie/{n}.flac',np.clip(w,-1,1),sr,subtype='PCM_16'); print(n,round(len(w)/sr,1),'s de voix en',round(time.time()-t0),'s |',k['text'][:90],flush=True)
    except Exception: traceback.print_exc()
