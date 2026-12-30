#!/bin/bash
# lance.sh <part> <total> : une machine fabrique sa part de la commande
set -o pipefail
mkdir -p sortie ~/.cache/studio; export HF_HOME=~/.cache/studio/hf PIP_CACHE_DIR=~/.cache/studio/pip HF_HUB_DISABLE_PROGRESS_BARS=1 TOKENIZERS_PARALLELISM=false
{ date; nproc; free -g | sed -n 2p; grep -m1 'model name' /proc/cpuinfo
sudo fallocate -l 10G /swapstudio && sudo chmod 600 /swapstudio && sudo mkswap -q /swapstudio && sudo swapon /swapstudio
pip install -q --index-url https://download.pytorch.org/whl/cpu torch==2.10.0 torchaudio==2.10.0 && pip install -q transformers==5.3.0 huggingface-hub==1.7.1 tokenizers==0.22.2 numpy==2.2.6 librosa==0.11.0 einops==0.8.2 pydantic==2.12.3 safetensors==0.7.0 soundfile==0.13.1 sentencepiece==0.2.1 tqdm simplejson sortedcontainers addict inflect wetext argbind && pip install -q --no-deps "git+https://github.com/OpenBMB/VoxCPM.git@300e4260b509066151d623dc9c0aa922cf82232b"
date; python3 studio/voix.py "$1" "$2"; date; } 2>&1 | tee "sortie/journal-$1.txt"
