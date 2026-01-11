from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import subprocess
import platform

app = FastAPI()

# Configuração de CORS: Permite que o Front-end comunique com o Back-end
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Online"}

@app.get("/ping/{host}")
def run_ping(host: str):
    """
    Executa um comando de ping no Sistema Operativo e devolve o status
    """
    #Define o parâmetro de contagem: '-c' para Unix (Mac/Linux), '-n' para Windows
    param = '-c' if platform.system().lower() != 'windows' else '-n'
    command = ['ping', param, '1', host]
    
    # Executa o comando e captura a saída
    process = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    " Se o código de retorno for 0, o host está activo"
    status = "ALIVE" if process.returncode == 0 else "DOWN"
    return {"host": host, "status": status}