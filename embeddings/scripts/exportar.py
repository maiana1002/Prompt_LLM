from datetime import datetime
from importlib import metadata
from pathlib import Path

import numpy as np
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font
from openpyxl.worksheet.datavalidation import DataValidation

from dados import carregar_tudo, montar_casos, CAMINHO_EXCEL, IDS_ESPERADOS
from embeddings import carregar_modelo, NOME_MODELO
from similaridade import calcular_matrizes, ANALISES

ARQUIVO_SAIDA = Path(r"C:\Users\Maiana\Desktop\TCC_Testes\embeddings\resultados\Resultados_Embeddings.xlsx")
OPCOES_AVALIACAO = '"Equivalente,Parcialmente equivalente,Diferente"'
NOMES_ABAS = {
    "passos": {"melhor": "Passos_Manual_IA", "inverso": "Passos_IA_Manual", "todas": "Passos_Todas"},
    "usabilidade": {"melhor": "Usab_Manual_IA", "inverso": "Usab_IA_Manual", "todas": "Usab_Todas"},
}


def linhas_manual_para_ia(matrizes):
    linhas = []
    for caso, d in matrizes.items():
        m = d["matriz"]
        for i, texto_m in enumerate(d["manual"]):
            j = int(np.argmax(m[i]))
            linhas.append({
                "ID Caso": caso,
                "Elemento manual": f"Manual {i + 1}",
                "Texto manual": texto_m,
                "Elemento IA mais semelhante": f"IA {j + 1}",
                "Texto IA": d["ia"][j],
                "Cosseno": round(float(m[i, j]), 6),
                "Avaliação humana": None,
                "Observações": None,
            })
    return pd.DataFrame(linhas)


def linhas_ia_para_manual(matrizes):
    linhas = []
    for caso, d in matrizes.items():
        m = d["matriz"]
        for j, texto_ia in enumerate(d["ia"]):
            i = int(np.argmax(m[:, j]))
            linhas.append({
                "ID Caso": caso,
                "Elemento IA": f"IA {j + 1}",
                "Texto IA": texto_ia,
                "Elemento manual mais semelhante": f"Manual {i + 1}",
                "Texto manual": d["manual"][i],
                "Cosseno": round(float(m[i, j]), 6),
                "Avaliação humana": None,
                "Observações": None,
            })
    return pd.DataFrame(linhas)


def linhas_todas(matrizes):
    linhas = []
    for caso, d in matrizes.items():
        m = d["matriz"]
        for i, texto_m in enumerate(d["manual"]):
            for j, texto_ia in enumerate(d["ia"]):
                linhas.append({
                    "ID Caso": caso,
                    "Elemento manual": f"Manual {i + 1}",
                    "Texto manual": texto_m,
                    "Elemento IA": f"IA {j + 1}",
                    "Texto IA": texto_ia,
                    "Cosseno": round(float(m[i, j]), 6),
                })
    return pd.DataFrame(linhas)


def montar_log(passos, usab):
    info = {
        "Modelo de embedding": NOME_MODELO,
        "Métrica de similaridade": "Cosseno entre vetores normalizados (equivale ao produto escalar)",
        "Arquivo de entrada": str(CAMINHO_EXCEL),
        "Ajustes na base usada": "Prefixo 'Verificação de usabilidade: ' removido dos itens da IA; 'Administrdor' corrigido para 'Administrador'",
        "Registros PASSOS": len(passos),
        "Registros USABILIDADE": len(usab),
        "Data de geração": datetime.now().strftime("%d/%m/%Y %H:%M"),
    }
    for pacote in ["numpy", "pandas", "openpyxl", "torch", "sentence-transformers"]:
        info[f"Versão {pacote}"] = metadata.version(pacote)
    return pd.DataFrame(list(info.items()), columns=["Campo", "Valor"])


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
            dv = DataValidation(type="list", formula1=OPCOES_AVALIACAO, allow_blank=True)
            ws.add_data_validation(dv)
            dv.add(f"{letra}2:{letra}{ws.max_row}")
    wb.save(caminho)


def verificar(abas, casos):
    erros = []
    for analise in ANALISES:
        nomes = NOMES_ABAS[analise]
        n_manual = sum(len(casos[c][analise]["Manual"]) for c in IDS_ESPERADOS)
        n_ia = sum(len(casos[c][analise]["IA"]) for c in IDS_ESPERADOS)
        n_pares = sum(
            len(casos[c][analise]["Manual"]) * len(casos[c][analise]["IA"])
            for c in IDS_ESPERADOS
        )
        if len(abas[nomes["melhor"]]) != n_manual:
            erros.append(f"{nomes['melhor']}: esperado {n_manual} linhas")
        if len(abas[nomes["inverso"]]) != n_ia:
            erros.append(f"{nomes['inverso']}: esperado {n_ia} linhas")
        if len(abas[nomes["todas"]]) != n_pares:
            erros.append(f"{nomes['todas']}: esperado {n_pares} linhas")
        for nome in nomes.values():
            if abas[nome]["Cosseno"].isna().any():
                erros.append(f"{nome}: há cosseno vazio")
    return erros


if __name__ == "__main__":
    passos, usab = carregar_tudo(CAMINHO_EXCEL)
    casos = montar_casos(passos, usab)
    modelo = carregar_modelo()

    abas = {}
    for analise in ANALISES:
        matrizes = calcular_matrizes(modelo, casos, analise)
        nomes = NOMES_ABAS[analise]
        abas[nomes["melhor"]] = linhas_manual_para_ia(matrizes)
        abas[nomes["inverso"]] = linhas_ia_para_manual(matrizes)
        abas[nomes["todas"]] = linhas_todas(matrizes)
    abas["Log"] = montar_log(passos, usab)

    ARQUIVO_SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(ARQUIVO_SAIDA, engine="openpyxl") as writer:
        for nome, df in abas.items():
            df.to_excel(writer, sheet_name=nome, index=False)
    formatar(ARQUIVO_SAIDA)

    for nome, df in abas.items():
        print(f"{nome}: {len(df)} linhas")
    erros = verificar(abas, casos)
    print("Verificações:", "OK" if not erros else "\n".join(erros))
    print(f"Arquivo gerado: {ARQUIVO_SAIDA}")