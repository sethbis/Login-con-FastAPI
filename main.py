from sqlmodel import SQLModel
from fastapi import FastAPI

app = FastAPI()
class Usuario(SQLModel):
    nombre_usuario: str
    contrasena: str
usuarios_db = [
    {"nombre_usuario": "matias", "contrasena": "password"},
    {"nombre_usuario": "dev", "contrasena": "12345"}
    
]
class UsuarioLogin(SQLModel):
    nombre_usuario: str
    contrasena: str


@app.post("/login")
async def iniciar_sesion(usuario: UsuarioLogin):
    for u in usuarios_db:
        if usuario.nombre_usuario == u["nombre_usuario"] and usuario.contrasena == u["contrasena"]:
            return {"mensaje": "Login correcto"}
    return {"mensaje": "Credenciales inválidas"}