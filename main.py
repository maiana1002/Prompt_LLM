
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from app.generators.caso_teste_generator import gerar_teste_usabilidade
from app.utils.json_utils import salvar_caso_json


app = FastAPI(
    title="Gerador de Casos de Teste de Usabilidade"
)

BASE_DIR = Path(__file__).resolve().parent


class EstoriaEntrada(BaseModel):
    estoria_usuario: str = Field(min_length=1)


@app.get("/")
def pagina_inicial():
    return FileResponse(
        BASE_DIR / "static" / "index.html"
    )


@app.post("/gerar-teste")
def gerar_teste(entrada: EstoriaEntrada):

    # Utiliza o gerador que já existe no projeto
    resultado = gerar_teste_usabilidade(
        entrada.estoria_usuario
    )

    # Salva somente casos válidos
    if resultado.get("valido") is True:

        caminho = salvar_caso_json(
            resultado["caso_teste"]
        )

        # Informa o caminho do arquivo salvo
        resultado["arquivo_salvo"] = str(caminho)

    return resultado
