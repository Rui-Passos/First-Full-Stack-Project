from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


# Create application
app = FastAPI()

# Ajuste de segurança para permitir que a página Web aceda ao Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Permite qualquer origem (ideal para estudo)
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "Engenheiro NOC em transição!", "message": "Sucesso total"}


# Define a route
@app.get("/")
def read_route():
    return {"message": "NOC server active and operational!"}

# Dynamic route that gets a name
@app.get("/greet/{name}")
def greet_user(name: str):
    return {
        "user: name,"
        "status": "Online",
        "quote": f"Hi {name}, this comes from your Python code!"
    }