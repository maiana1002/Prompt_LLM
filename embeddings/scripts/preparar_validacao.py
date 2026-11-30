import random
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

PASTA = Path(r"C:\Users\Maiana\Desktop\TCC_Testes\embeddings\resultados")
ARQUIVO_RES = PASTA / "Resultados_Embeddings.xlsx"
SAIDA_CEGA = PASTA / "Validacao_Cega.xlsx"
SAIDA_CHAVE = PASTA / "Validacao_Chave_NAO_ABRIR_ATE_CONCLUIR.xlsx"
SEMENTE = 42
OPCOES = '"Equivalente,Parcialmente equivalente,Diferente"'
CHAVE_PARES = ["Análise", "ID Caso", "Elemento manual", "Elemento IA"]


def normalizar(df, analise, direcao):
    if direcao == "Manual para IA":
        base = pd.DataFrame({
            "ID Caso": df["ID Caso"],
            "Elemento manual": df["Elemento manual"],
            "Texto manual": df["Texto manual"],
            "Elemento IA": df["Elemento IA mais semelhante"],
            "Texto IA": df["Texto IA"],
            "Cosseno": df["Cosseno"],
        })
    else:
        base = pd.DataFrame({
            "ID Caso": df["ID Caso"],
            "Elemento manual": df["Elemento manual mais semelhante"],
            "Texto manual": df["Texto manual"],
            "Elemento IA": df["Elemento IA"],
            "Texto IA": df["Texto IA"],
            "Cosseno": df["Cosseno"],
        })
    base["Análise"] = analise
    base["Direção"] = direcao
    return base


def montar_pares():
    partes = [
        normalizar(pd.read_excel(ARQUIVO_RES, sheet_name="Passos_Manual_IA"), "Passos", "Manual para IA"),
        normalizar(pd.read_excel(ARQUIVO_RES, sheet_name="Passos_IA_Manual"), "Passos", "IA para Manual"),
        normalizar(pd.read_excel(ARQUIVO_RES, sheet_name="Usab_Manual_IA"), "Usabilidade", "Manual para IA"),
        normalizar(pd.read_excel(ARQUIVO_RES, sheet_name="Usab_IA_Manual"), "Usabilidade", "IA para Manual"),
    ]
    todos = pd.concat(partes, ignore_index=True)
    unicos = todos.groupby(CHAVE_PARES, as_index=False).agg(**{
        "Texto manual": ("Texto manual", "first"),
        "Texto IA": ("Texto IA", "first"),
        "Cosseno": ("Cosseno", "first"),
        "Direção": ("Direção", lambda s: " e ".join(sorted(set(s)))),
    })
    unicos = unicos.sort_values(CHAVE_PARES).reset_index(drop=True)
    ordem = list(range(len(unicos)))
    random.Random(SEMENTE).shuffle(ordem)
    unicos = unicos.iloc[ordem].reset_index(drop=True)
    unicos.insert(0, "Código", [f"V{i + 1:03d}" for i in range(len(unicos))])
    return unicos


def formatar(caminho):
    wb = load_workbook(caminho)
    for ws in wb.worksheets:
        ws.freeze_panes = "A2"
        for c in ws[1]:
            c.font = Font(bold=True)
        for col in ws.columns:
            letra = col[0].column_letter
            maior = max(len(str(c.value)) if c.value is not None else 0 for c in col)
            ws.column_dimensions[letra].width = min(max(12, maior + 2), 70)
        for linha in ws.iter_rows(min_row=2):
            for c in linha:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        cabecalhos = [c.value for c in ws[1]]
        if "Avaliação humana" in cabecalhos:
            letra = ws.cell(row=1, column=cabecalhos.index("Avaliação humana") + 1).column_letter
            dv = DataValidation(type="list", formula1=OPCOES, allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(f"{letra}2:{letra}{ws.max_row}")
    wb.save(caminho)


if __name__ == "__main__":
    unicos = montar_pares()
    cega = unicos[["Código", "Análise", "ID Caso", "Texto manual", "Texto IA"]].copy()
    cega["Avaliação humana"] = None
    cega["Observações"] = None
    chave = unicos[["Código", "Análise", "ID Caso", "Elemento manual", "Elemento IA", "Cosseno", "Direção"]]

    with pd.ExcelWriter(SAIDA_CEGA, engine="openpyxl") as w:
        cega.to_excel(w, sheet_name="Validacao", index=False)
    with pd.ExcelWriter(SAIDA_CHAVE, engine="openpyxl") as w:
        chave.to_excel(w, sheet_name="Chave", index=False)
    formatar(SAIDA_CEGA)
    formatar(SAIDA_CHAVE)

    assert cega["Código"].is_unique and len(cega) == len(chave)
    print(f"Pares únicos para validação: {len(cega)}")
    print("Por análise:", cega["Análise"].value_counts().to_dict())
    print("Cosseno presente na versão cega:", "Cosseno" in cega.columns)
    print(f"Arquivo cego: {SAIDA_CEGA}")
    print(f"Chave (não abrir até concluir): {SAIDA_CHAVE}")