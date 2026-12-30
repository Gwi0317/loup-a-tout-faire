import json,os
C=json.load(open('commandes/commande.json')); print(json.dumps(list(range(int(C.get('machines',1))))))
