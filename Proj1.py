import pandas as pd
import matplotlib.pyplot as plt

# ----------------------------------------
# 1. LER O ARQUIVO CSV
# ----------------------------------------
df = pd.read_csv("gastos.csv")

print("=== ANALISADOR DE GASTOS PESSOAIS ===\n")
print("Primeiras linhas do arquivo:")
print(df.head(), "\n")


# ----------------------------------------
# 2. TOTAL GERAL GASTO NO MÊS
# ----------------------------------------
total = df["valor"].sum()
print(f"💰 Total gasto no mês: R$ {total:.2f}\n")


# ----------------------------------------
# 3. TOTAL POR CATEGORIA
# ----------------------------------------
por_categoria = df.groupby("categoria")["valor"].sum().sort_values(ascending=False)

print("📂 Gastos por categoria:")
for categoria, valor in por_categoria.items():
    print(f"   {categoria}: R$ {valor:.2f}")
print()


# ----------------------------------------
# 4. DIA EM QUE MAIS GASTOU
# ----------------------------------------
por_dia = df.groupby("data")["valor"].sum()
dia_mais_gasto = por_dia.idxmax()
valor_mais_gasto = por_dia.max()

print(f"📅 Dia com mais gastos: {dia_mais_gasto} (R$ {valor_mais_gasto:.2f})\n")


# ----------------------------------------
# 5. GRÁFICO DE PIZZA
# ----------------------------------------
plt.figure(figsize=(7, 7))
plt.pie(
    por_categoria,
    labels=por_categoria.index,
    autopct="%1.1f%%",  # mostra a porcentagem em cada fatia
    startangle=140
)
plt.title("Distribuição de Gastos por Categoria")
plt.tight_layout()
plt.savefig("grafico_gastos.png")  # salva como imagem
plt.show()
print("📊 Gráfico salvo como 'grafico_gastos.png'")


# ----------------------------------------
# 6. EXPORTAR RESUMO EM TXT
# ----------------------------------------
with open("resumo_gastos.txt", "w", encoding="utf-8") as f:
    f.write("=== RESUMO DE GASTOS DO MÊS ===\n\n")
    f.write(f"Total gasto: R$ {total:.2f}\n\n")
    f.write("Por categoria:\n")
    for categoria, valor in por_categoria.items():
        f.write(f"  {categoria}: R$ {valor:.2f}\n")
    f.write(f"\nDia com mais gastos: {dia_mais_gasto} (R$ {valor_mais_gasto:.2f})\n")

print("📝 Resumo salvo como 'resumo_gastos.txt'")