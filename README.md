# 📊 Análise de Receita — BSkincare

Script Python para análise de receita, lucro e visualização gráfica dos produtos da marca **BSkincare**, com foco no estado do Rio de Janeiro.

---

## 📋 Descrição

> ⚠️ **Aviso:** os dados utilizados neste projeto são **fictícios**, criados apenas para fins de demonstração e estudo.

O projeto simula um cenário de análise financeira para uma linha de produtos de skincare. A partir de dados de preço e quantidade vendida, o script calcula a receita total por produto, o investimento realizado e o lucro final — além de gerar um gráfico horizontal comparativo das receitas.

---

## 🛍️ Produtos Analisados

| Produto             | Preço (R$) | Quantidade |
|---------------------|-----------|------------|
| Sérum Diurno        | 500       | 5.000      |
| Hidratante Facial   | 150       | 7.500      |
| Vitamina C          | 365       | 6.300      |
| Protetor Solar      | 670       | 2.500      |
| Creme para os Olhos | 250       | 8.550      |
| Sérum Noturno       | 855       | 3.650      |

---

## ⚙️ Funcionalidades

- **`calculando_receita()`** — Calcula a receita total por produto (`Preço × Quantidade`) e adiciona a coluna ao DataFrame.
- **`soma_receita_total()`** — Retorna a soma de todas as receitas.
- **`investimento()`** — Retorna o total investido em todos os produtos.
- **`calculando_lucro()`** — Retorna o lucro líquido (`Receita Total − Investimento`).
- **`grafico_receita(pasta)`** — Gera e salva um gráfico de barras horizontais ordenado por receita, com escala de cores do vermelho ao verde.

---

## 📦 Requisitos

- Python 3.8+
- pandas
- numpy
- matplotlib

Instale as dependências com:

```bash
pip install pandas numpy matplotlib
```

---

## ▶️ Como executar

```bash
python 01analisando_dados.py
```

A execução exibe no terminal:

- Tabela com receita por produto
- Total investido
- Receita total
- Lucro

E salva o gráfico em:

```
imagens/grafico_receita.png
```

> A pasta `imagens/` é criada automaticamente caso não exista.

---

## 📁 Estrutura do projeto

```
Treino1/
├── 01analisando_dados.py     # Script principal
└── imagens/
    └── grafico_receita.png   # Gerado na execução
```

---

## 📈 Exemplo de saída

```
=== Tabela de Receita ===
             Produto  Preco  Quantidade  ...  Receita Total
0       Serúm Diurno    500        5000  ...      2500000
...

=== Total Investido ===
R$ 14.650,00

=== Receita Total ===
R$ 18.077.500,00

=== Lucro ===
R$ 18.062.850,00

=== Gráfico salvo em: imagens/grafico_receita.png ===
```
