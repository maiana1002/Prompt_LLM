from pathlib import Path
import numpy as np
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

from dados import carregar_tudo, montar_casos, CAMINHO_EXCEL, IDS_ESPERADOS
from embeddings import carregar_modelo, gerar_embeddings

PASTA = Path(r"C:\Users\Maiana\Desktop\TCC_Testes\embeddings\resultados\caso_a_caso")
OPCOES = '"Sim,Parcialmente,Não"'


def juntar_passos(lista):
    return " ".join(f"{i + 1}. {t}" for i, t in enumerate(lista))


def matriz_casos(modelo, casos):
    manuais = [juntar_passos(casos[c]["passos"]["Manual"]) for c in IDS_ESPERADOS]
    ias = [juntar_passos(casos[c]["passos"]["IA"]) for c in IDS_ESPERADOS]
    em = gerar_embeddings(modelo, manuais)
    ei = gerar_embeddings(modelo, ias)
    return em @ ei.T, manuais, ias


def resumo(M):
    linhas = []
    acertos = 0
    n = len(IDS_ESPERADOS)
    for i, caso in enumerate(IDS_ESPERADOS):
        mesma = float(M[i, i])
        outras = [float(M[i, j]) for j in range(n) if j != i]
        mais_proximo = IDS_ESPERADOS[int(np.argmax(M[i]))]
        coerente = mais_proximo == caso
        acertos += int(coerente)
        linhas.append({
            "Caso": caso,
            "Cosseno (mesma história)": round(mesma, 3),
            "Cosseno médio (outras histórias)": round(float(np.mean(outras)), 3),
            "Caso gerado mais semelhante": mais_proximo,
            "Coerente": "Sim" if coerente else "Não",
        })
    return pd.DataFrame(linhas), acertos


def formatar(caminho):
    wb = load_workbook(caminho)
    for ws in wb.worksheets:
        ws.freeze_panes = "A2"
        for c in ws[1]:
            c.font = Font(bold=True)
        for col in ws.columns:
            letra = col[0].column_letter
            maior = max(len(str(c.value)) if c.value is not None else 0 for c in col)
            ws.column_dimensions[letra].width = min(max(14, maior + 2), 90)
        for linha in ws.iter_rows(min_row=2):
            for c in linha:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        cabecalhos = [c.value for c in ws[1]]
        if "Mesma ação principal?" in cabecalhos:
            letra = ws.cell(row=1, column=cabecalhos.index("Mesma ação principal?") + 1).column_letter
            dv = DataValidation(type="list", formula1=OPCOES, allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(f"{letra}2:{letra}{ws.max_row}")
    wb.save(caminho)


def planilha_avaliacao(casos, caminho):
    historias = pd.read_excel(CAMINHO_EXCEL, sheet_name="RESUMO", header=3)
    historias = historias[historias["ID Caso"].isin(IDS_ESPERADOS)].set_index("ID Caso")["História de usuário"]
    linhas = []
    for c in IDS_ESPERADOS:
        linhas.append({
            "Caso": c,
            "História de usuário": historias.get(c, ""),
            "Passos do caso manual": juntar_passos(casos[c]["passos"]["Manual"]),
            "Passos do caso gerado pela IA": juntar_passos(casos[c]["passos"]["IA"]),
            "Mesma ação principal?": None,
            "Observações": None,
        })
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(caminho, engine="openpyxl") as w:
        pd.DataFrame(linhas).to_excel(w, sheet_name="Avaliacao", index=False)
    formatar(caminho)


if __name__ == "__main__":
    PASTA.mkdir(parents=True, exist_ok=True)
    passos, usab = carregar_tudo(CAMINHO_EXCEL)
    casos = montar_casos(passos, usab)
    modelo = carregar_modelo()

    M, manuais, ias = matriz_casos(modelo, casos)
    pd.DataFrame(
        M,
        index=[f"Manual {c}" for c in IDS_ESPERADOS],
        columns=[f"IA {c}" for c in IDS_ESPERADOS],
    ).round(6).to_csv(PASTA / "matriz_casos.csv", sep=";", decimal=",", encoding="utf-8-sig")

    tabela, acertos = resumo(M)
    tabela.to_excel(PASTA / "resultado_caso_a_caso.xlsx", index=False)

    print(tabela.to_string(index=False))
    mesma = tabela["Cosseno (mesma história)"]
    print(f"\nCosseno da mesma história: mediana {mesma.median():.3f} | mín {mesma.min():.3f} | máx {mesma.max():.3f}")
    print(f"Cosseno médio com outras histórias: {tabela['Cosseno médio (outras histórias)'].mean():.3f}")
    print(f"Identificação: {acertos} de 10 (acaso: 1 de 10)")

    planilha_avaliacao(casos, PASTA / "avaliacao_mesma_acao.xlsx")
    print(f"\nArquivos gerados em: {PASTA}")