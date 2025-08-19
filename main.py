import os
import sys
import shutil
import time
import logging

#Configuração do arquivo LOG
LOG = '%(asctime)s:%(levelname)s:%(filename)s:%(message)s'
logging.basicConfig(filename='Debug.txt',filemode='w', level=logging.DEBUG,format=LOG)

ORIGEM = r"\\192.168.2.253\Dados"
DESTINO = r"D:\\"

NOME_BKP = f'backup_{time.strftime("%d%m%y_%H%M%S")}'

DESTINO_FINAL = os.path.join(DESTINO, NOME_BKP)

#Validar se o Disco D está conectado
if not os.path.exists(DESTINO):
    logging.error('Disco não localizado!')
    raise SystemExit
    
    
#Validar se a pasta destino está OK!
try:
    os.makedirs(DESTINO_FINAL, exist_ok=True)
except Exception as e:
    logging.error(f'Erro na pasta destino final! {e}')
    
total = len(os.listdir(ORIGEM))
count = 0

#Backup
try:
    for pastas in os.listdir(ORIGEM):
        count += 1
        CAMINHO_ORIGEM = os.path.join(ORIGEM, pastas)
        CAMINHO_DESTINO = os.path.join(DESTINO_FINAL, pastas)
       
        try:
            if os.path.isdir(CAMINHO_ORIGEM):
                shutil.copytree(CAMINHO_ORIGEM, CAMINHO_DESTINO, dirs_exist_ok=True)
            else:
                shutil.copy2(CAMINHO_ORIGEM, CAMINHO_DESTINO) 
            
            msg = f' {pastas} COPIADA! ({count}/{total})'
            print(msg)
            progress = int((count / total) * 50)
            barra = "[" + "#" * progress + " " * (50 - progress) + "]"
            sys.stdout.write(f'\r{barra} {count}/{total}')
            sys.stdout.flush()
            logging.info(f'{pastas} COPIADA COM SUCESSO!') 
            logging.info(msg)
        except Exception as e:
           print(f'Erro ao copiar {pastas}: {e}')
           logging.error(f'Erro ao copiar {pastas}: {e}')
except Exception as e:
    logging.error(f'Erro no backup {e}', exc_info=True)



