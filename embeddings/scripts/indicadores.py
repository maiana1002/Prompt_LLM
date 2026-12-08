from pathlib import Path
import pandas as pd

PASTA = Path(r"C:\Users\Maiana\Desktop\TCC_Testes\embeddings\resultados")
CEGA = PASTA / "Validacao_Cega.xlsx"
CHAVE = PASTA / "Validacao_Chave_NAO_ABRIR_ATE_CONCLUIR.xlsx"
CATS = ["Equivalente", "Parcialmente equivalente", "Diferente"]
OK = ["Equivalente", "Parcialmente equivalente"]

cega = pd.read_excel(CEGA, sheet_name="Validacao", engine="openpyxl")
chave = pd.read_excel(CHAVE, sheet_name="Chave", engine="openpyxl")
df = chave.merge(cega[["Código", "Avaliação humana"]], on="Código", how="left")
if df["Avaliação humana"].isna().any():
    raise ValueError("Há pares sem classificação humana")
print(f"Pares cruzados: {len(df)}")

print("\n1. Totais por categoria")
for a in ["Passos", "Usabilidade"]:
    sub = df[df["Análise"] == a]
    c = sub["Avaliação humana"].value_counts()
    print(f"{a} (n={len(sub)}): " + " | ".join(f"{k}: {c.get(k, 0)}" for k in CATS))
c = df["Avaliação humana"].value_counts()
print(f"Total (n={len(df)}): " + " | ".join(f"{k}: {c.get(k, 0)}" for k in CATS))

print("\n2. Cosseno por categoria (todos os pares)")
for k in CATS:
    v = df.loc[df["Avaliação humana"] == k, "Cosseno"]
    if len(v):
        print(f"{k} (n={len(v)}): mediana {v.median():.3f} | média {v.mean():.3f} | mín {v.min():.3f} | máx {v.max():.3f}")

print("\n3. Cosseno por categoria, só melhores pares de manuais para a IA")
man = df[df["Direção"].str.contains("Manual para IA")]
for k in CATS:
    v = man.loc[man["Avaliação humana"] == k, "Cosseno"]
    if len(v):
        print(f"{k} (n={len(v)}): mediana {v.median():.3f}")

print("\n4. Itens com melhor correspondência equivalente ou parcial")
for a in ["Passos", "Usabilidade"]:
    m = df[(df["Análise"] == a) & df["Direção"].str.contains("Manual para IA")]
    i = df[(df["Análise"] == a) & df["Direção"].str.contains("IA para Manual")]
    mo = m["Avaliação humana"].isin(OK).sum()
    io = i["Avaliação humana"].isin(OK).sum()
    print(f"{a}: manuais {mo}/{len(m)} ({100*mo/len(m):.1f}%) | IA {io}/{len(i)} ({100*io/len(i):.1f}%)")
mo = man["Avaliação humana"].isin(OK).sum()
io = df[df["Direção"].str.contains("IA para Manual")]["Avaliação humana"].isin(OK).sum()
print(f"Total: manuais {mo}/{len(man)} ({100*mo/len(man):.1f}%) | IA {io}/{len(man)} ({100*io/len(man):.1f}%)")

print("\n5. Por caso: manuais com correspondência equivalente ou parcial")
t = man.assign(ok=man["Avaliação humana"].isin(OK)).groupby(["Análise", "ID Caso"])["ok"].agg(["sum", "count"]).reset_index()
t["n"] = t["ID Caso"].str[2:].astype(int)
print(t.sort_values(["Análise", "n"]).drop(columns="n").to_string(index=False))