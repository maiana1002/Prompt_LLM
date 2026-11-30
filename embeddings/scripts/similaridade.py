from pathlib import Path
import numpy as np
import pandas as pd

from dados import carregar_tudo, montar_casos, CAMINHO_EXCEL, IDS_ESPERADOS
from embeddings import carregar_modelo, gerar_embeddings

PASTA_RESULTADOS = Path(r"C:\Users\Maiana\Desktop\TCC_Testes\embeddings\resultados\matrizes")
ANALISES = ["passos", "usabilidade"]


def calcular_matrizes(modelo, casos, analise):
    matrizes = {}
    for caso in IDS_ESPERADOS:
        manuais = casos[caso][analise]["Manual"]
        ias = casos[caso][analise]["IA"]
        em = gerar_embeddings(modelo, manuais)
        ei = gerar_embeddings(modelo, ias)
        matrizes[caso] = {
            "manual": manuais,
            "ia": ias,
            "matriz": em @ ei.T,
        }
    return matrizes


def tabela_matriz(d):
    return pd.DataFrame(
        d["matriz"],
        index=[f"Manual {i + 1}" for i in range(len(d["manual"]))],
        columns=[f"IA {j + 1}" for j in range(len(d["ia"]))],
    )


def salvar_matrizes(matrizes, analise):
    PASTA_RESULTADOS.mkdir(parents=True, exist_ok=True)
    for caso, d in matrizes.items():
        tabela_matriz(d).round(6).to_csv(
            PASTA_RESULTADOS / f"{analise}_{caso}.csv",
            sep=";",
            decimal=",",
            encoding="utf-8-sig",
        )


def cosseno_independente(modelo, texto_a, texto_b):
    va, vb = modelo.encode([texto_a, texto_b], convert_to_numpy=True, normalize_embeddings=False)
    return float(np.dot(va, vb) / (np.linalg.norm(va) * np.linalg.norm(vb)))


if __name__ == "__main__":
    passos, usab = carregar_tudo(CAMINHO_EXCEL)
    casos = montar_casos(passos, usab)
    modelo = carregar_modelo()

    for analise in ANALISES:
        print(f"\n=== {analise.upper()} ===")
        matrizes = calcular_matrizes(modelo, casos, analise)
        salvar_matrizes(matrizes, analise)

        for caso, d in matrizes.items():
            r, c = d["matriz"].shape
            print(f"{caso}: {r} manuais x {c} IA")

        valores = np.concatenate([d["matriz"].ravel() for d in matrizes.values()])
        print(f"Valores: mínimo {valores.min():.4f} | máximo {valores.max():.4f}")

        d = matrizes["CT1"]
        independente = cosseno_independente(modelo, d["manual"][0], d["ia"][0])
        diferenca = abs(float(d["matriz"][0, 0]) - independente)
        print(
            f"Verificação CT1 (Manual 1 x IA 1): matriz {d['matriz'][0, 0]:.6f} | "
            f"independente {independente:.6f} | diferença {diferenca:.2e}"
        )

        print("\nMatriz CT1:")
        print(tabela_matriz(d).round(3).to_string())

    print(f"\nMatrizes salvas em: {PASTA_RESULTADOS}")