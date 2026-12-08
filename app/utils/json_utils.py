import json
import os
from datetime import datetime


def salvar_caso_json(caso_teste: dict):

    pasta = "casos_gerados"

    # Cria a pasta caso ela ainda não exista
    os.makedirs(pasta, exist_ok=True)

    # Gera um nome único usando data e hora
    data_hora = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    nome_arquivo = f"caso_teste_{data_hora}.json"

    caminho = os.path.join(
        pasta,
        nome_arquivo
    )

    with open(
        caminho,
        "w",
        encoding="utf-8"
    ) as arquivo:
        json.dump(
            caso_teste,
            arquivo,
            indent=2,
            ensure_ascii=False
        )

    return caminho