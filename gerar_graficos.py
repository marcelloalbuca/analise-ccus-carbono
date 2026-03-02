import pandas as pd
import matplotlib.pyplot as plt


plt.rcParams["font.family"] = "DejaVu Sans"

def grafico_barras(df, x, y, titulo, xlabel, ylabel, out_png):
    plt.figure()
    plt.bar(df[x], df[y])
    plt.title(titulo)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(out_png, dpi=200)
    plt.close()

# 1) Potencial de armazenamento por bacia (ex.: Santos, Campos, Recôncavo)
# CSV esperado: bacias_potencial.csv
# colunas: Bacia,Potencial_Armazenamento_MtCO2
df_bacias = pd.read_csv("bacias_potencial.csv")
grafico_barras(
    df_bacias,
    "Bacia",
    "Potencial_Armazenamento_MtCO2",
    "Potencial de Armazenamento de CO₂ por Bacia Sedimentar",
    "Bacia Sedimentar",
    "Potencial (MtCO₂)",
    "figura_potencial_bacias.png",
)

# 2) Emissões por região (ou por setor, se você preferir)
# CSV esperado: emissoes_regiao.csv
# colunas: Regiao,Emissao_MtCO2
df_reg = pd.read_csv("emissoes_regiao.csv")
grafico_barras(
    df_reg,
    "Regiao",
    "Emissao_MtCO2",
    "Distribuição de Emissões de CO₂ por Região",
    "Região",
    "Emissões (MtCO₂)",
    "figura_emissoes_regiao.png",
)

# 3) Gráfico 3 – Comparação entre Emissões e Potencial
# Um gráfico comparativo mostrando:
# Total estimado de emissões
# Total estimado de potencial
categorias = ["Emissões Totais", "Potencial Total"]
valores = [1035, 52000]  # substituir pelos seus totais reais

plt.figure()
plt.bar(categorias, valores)
plt.title("Comparação entre Emissões e Potencial de Armazenamento")
plt.ylabel("MtCO₂")
plt.tight_layout()
plt.savefig("figura_comparacao_global.png", dpi=200)
plt.close()

print("OK: gráficos gerados -> figura_potencial_bacias.png / figura_emissoes_regiao.png")