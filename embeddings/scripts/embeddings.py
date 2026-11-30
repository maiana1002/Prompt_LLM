import numpy as np
from sentence_transformers import SentenceTransformer

NOME_MODELO = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def carregar_modelo(nome=NOME_MODELO):
    return SentenceTransformer(nome)


def gerar_embeddings(modelo, lista_textos):
    return modelo.encode(
        lista_textos,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    )


if __name__ == "__main__":
    from dados import carregar_tudo, montar_casos, CAMINHO_EXCEL

    passos, usab = carregar_tudo(CAMINHO_EXCEL)
    casos = montar_casos(passos, usab)

    modelo = carregar_modelo()
    print("Modelo:", NOME_MODELO)
    print("Dimensão do vetor:", modelo.get_sentence_embedding_dimension())
    print("Limite de tokens por texto:", modelo.max_seq_length)

    textos_passos = passos["Texto original"].astype(str).tolist()
    textos_usab = usab["Texto original"].astype(str).tolist()

    vec_passos = gerar_embeddings(modelo, textos_passos)
    vec_usab = gerar_embeddings(modelo, textos_usab)

    print(f"PASSOS: {vec_passos.shape[0]} vetores de dimensão {vec_passos.shape[1]}")
    print(f"USABILIDADE: {vec_usab.shape[0]} vetores de dimensão {vec_usab.shape[1]}")

    normas = np.linalg.norm(np.vstack([vec_passos, vec_usab]), axis=1)
    print(f"Norma dos vetores: mínima {normas.min():.4f} | máxima {normas.max():.4f}")

    limite = modelo.max_seq_length
    acima = sum(
        1
        for t in textos_passos + textos_usab
        if len(modelo.tokenizer(t)["input_ids"]) > limite
    )
    print("Textos acima do limite de tokens:", acima)

    a = casos["CT1"]["passos"]["Manual"][0]
    b = casos["CT1"]["passos"]["IA"][0]
    c = casos["CT4"]["passos"]["Manual"][0]
    va, vb, vc = gerar_embeddings(modelo, [a, b, c])
    print("\nTeste de sanidade (textos da planilha; não são resultados da pesquisa):")
    print(f"  '{a}' x '{b}': {float(np.dot(va, vb)):.4f}")
    print(f"  '{a}' x '{c}': {float(np.dot(va, vc)):.4f}")