import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os


class Produtos:
    def __init__(self):
        self.produto = pd.DataFrame({
            "Produto": ["Serúm Diurno", "Hidratante Facial", "Vitamina C", "Protetor Solar", "Creme para o olhos", "Serúm Noturno"],
            "Preco": [500, 150, 365, 670, 250, 855],
            "Quantidade": [5000, 7500, 6300, 2500, 8550, 3650],
            "Valor Investido": [3000, 2500, 1000, 1500, 5000, 1650],
            "Marca": ["BSkincare"] * 6,
            "Estado de venda": ["Rio de Janeiro"] * 6
        })

    def calculando_receita(self):
        self.produto["Receita Total"] = self.produto["Preco"] * self.produto["Quantidade"]
        return self.produto

    def soma_receita_total(self):
        return self.produto["Receita Total"].sum()

    def investimento(self):
        return self.produto["Valor Investido"].sum()

    def calculando_lucro(self):
        lucro = self.soma_receita_total() - self.investimento()
        return lucro

    def grafico_receita(self, pasta="imagens"):
        self.calculando_receita()

        os.makedirs(pasta, exist_ok=True)  # ✅ Cria a pasta automaticamente se não existir

        df_ordenado = self.produto.sort_values("Receita Total", ascending=True)

        cores = plt.cm.RdYlGn(np.linspace(0.2, 0.9, len(df_ordenado)))

        fig, ax = plt.subplots(figsize=(10, 6))

        barras = ax.barh(df_ordenado["Produto"], df_ordenado["Receita Total"], color=cores)

        for barra, valor in zip(barras, df_ordenado["Receita Total"]):
            ax.text(
                valor * 0.98, barra.get_y() + barra.get_height() / 2,
                f"R$ {valor:,.0f}",
                va="center", ha="right", fontsize=10, color="white", fontweight="bold"
            )

        ax.set_title("Receita por Produto (Menor → Maior)", fontsize=14, fontweight="bold", pad=15)
        ax.set_xlabel("Receita Total (R$)", fontsize=11)
        ax.set_ylabel("Produto", fontsize=11)
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"R$ {x:,.0f}"))
        ax.grid(axis="x", linestyle="--", alpha=0.5)
        ax.spines[["top", "right"]].set_visible(False)

        plt.tight_layout()
        caminho = os.path.join(pasta, "grafico_receita.png")
        plt.savefig(caminho, dpi=150, bbox_inches="tight")  # ✅ Salva na pasta
        print(f"\n=== Gráfico salvo em: {caminho} ===")
        plt.show()


p = Produtos()
p.calculando_receita()

print("=== Tabela de Receita ===")
print(p.calculando_receita())

print("\n=== Total Investido ===")
print(f"R$ {p.investimento():,.2f}")

print("\n=== Receita Total ===")
print(f"R$ {p.soma_receita_total():,.2f}")

print("\n=== Lucro ===")
print(f"R$ {p.calculando_lucro():,.2f}")

p.grafico_receita()