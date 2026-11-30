from pathlib import Path
import pandas as pd

CAMINHO_EXCEL = Path(r"C:\Users\Maiana\Desktop\TCC_Testes\embeddings\dados\Base_Embeddings_Casos_Teste.xlsx")

IDS_ESPERADOS = [f"CT{i}" for i in range(1, 11)]
ORIGENS = ["Manual", "IA"]
COLUNAS = ["ID Caso", "Origem", "Nº item", "Texto original"]
TOTAIS_ESPERADOS = {
    "PASSOS": {"Manual": 50, "IA": 35},
    "USABILIDADE": {"Manual": 40, "IA": 35},
}


def carregar_aba(caminho, aba):
    df = pd.read_excel(caminho, sheet_name=aba, engine="openpyxl")
    faltando = [c for c in COLUNAS if c not in df.columns]
    if faltando:
        raise ValueError(f"Aba {aba}: colunas ausentes: {faltando}")
    return df[COLUNAS].copy()


def validar_aba(df, aba):
    erros = []
    if df.isna().any().any():
        erros.append(f"{aba}: há células vazias")
    if not df["ID Caso"].isin(IDS_ESPERADOS).all():
        erros.append(f"{aba}: há IDs fora de CT1 a CT10")
    if not df["Origem"].isin(ORIGENS).all():
        erros.append(f"{aba}: há origens diferentes de Manual ou IA")
    if df.duplicated(subset=["ID Caso", "Origem", "Nº item"]).any():
        erros.append(f"{aba}: há itens duplicados")
    for origem, esperado in TOTAIS_ESPERADOS[aba].items():
        total = int((df["Origem"] == origem).sum())
        if total != esperado:
            erros.append(f"{aba}: {origem} esperado {esperado}, encontrado {total}")
    return erros


def carregar_tudo(caminho=CAMINHO_EXCEL):
    passos = carregar_aba(caminho, "PASSOS")
    usabilidade = carregar_aba(caminho, "USABILIDADE")
    erros = validar_aba(passos, "PASSOS") + validar_aba(usabilidade, "USABILIDADE")
    if erros:
        raise ValueError("\n".join(erros))
    return passos, usabilidade


def textos(df, caso, origem):
    sub = df[(df["ID Caso"] == caso) & (df["Origem"] == origem)].sort_values("Nº item")
    return sub["Texto original"].astype(str).tolist()


def montar_casos(passos, usabilidade):
    casos = {}
    for caso in IDS_ESPERADOS:
        casos[caso] = {
            "passos": {o: textos(passos, caso, o) for o in ORIGENS},
            "usabilidade": {o: textos(usabilidade, caso, o) for o in ORIGENS},
        }
    total_passos = sum(len(v) for c in casos.values() for v in c["passos"].values())
    total_usab = sum(len(v) for c in casos.values() for v in c["usabilidade"].values())
    if total_passos != len(passos) or total_usab != len(usabilidade):
        raise ValueError("Registros perdidos na separação por caso e origem")
    return casos


def alertas(passos, usabilidade):
    avisos = []
    n_prefixo = usabilidade["Texto original"].astype(str).str.startswith("Verificação de usabilidade").sum()
    if n_prefixo:
        avisos.append(f"USABILIDADE: {n_prefixo} itens ainda começam com 'Verificação de usabilidade'")
    for nome, df in [("PASSOS", passos), ("USABILIDADE", usabilidade)]:
        n_typo = df["Texto original"].astype(str).str.contains("Administrdor").sum()
        if n_typo:
            avisos.append(f"{nome}: {n_typo} ocorrência(s) de 'Administrdor'")
    return avisos


if __name__ == "__main__":
    passos, usabilidade = carregar_tudo(CAMINHO_EXCEL)
    casos = montar_casos(passos, usabilidade)

    print(f"PASSOS: {len(passos)} registros | USABILIDADE: {len(usabilidade)} registros")
    print(f"{'Caso':<6}{'Passos M':>9}{'Passos IA':>10}{'Usab M':>8}{'Usab IA':>9}")
    for caso, d in casos.items():
        print(
            f"{caso:<6}"
            f"{len(d['passos']['Manual']):>9}"
            f"{len(d['passos']['IA']):>10}"
            f"{len(d['usabilidade']['Manual']):>8}"
            f"{len(d['usabilidade']['IA']):>9}"
        )
    print("Todos os registros foram separados sem perdas.")

    for aviso in alertas(passos, usabilidade):
        print("AVISO:", aviso)