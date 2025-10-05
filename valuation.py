import yfinance as yf


def dcf_valuation(eps, growth_rate, discount_rate, years=5):
    """
    Calcula o valuation de uma ação usando o modelo DCF.

    eps: lucro por ação atual
    growth_rate: taxa de crescimento anual esperada (ex: 0.10 para 10%)
    discount_rate: taxa de desconto (ex: 0.10 para 10%)
    years: número de anos projetados
    """
    valuation = 0
    for t in range(1, years + 1):
        future_eps = eps * ((1 + growth_rate) ** t)
        discounted_eps = future_eps / ((1 + discount_rate) ** t)
        valuation += discounted_eps
    return round(valuation, 2)


# === Parte 1: Coleta de dados da ação ===
ticker_symbol = "VULC3.SA"  # Você pode trocar por qualquer ação da B3
ticker = yf.Ticker(ticker_symbol)

try:
    eps_atual = ticker.info['trailingEps']
    print(f"EPS atual da {ticker_symbol}: R$ {eps_atual}")
except KeyError:
    print("Não foi possível obter o EPS da ação.")
    eps_atual = None

# === Parte 2: Parâmetros do modelo DCF ===
taxa_crescimento = 0.10  # 10% ao ano
taxa_desconto = 0.12  # 12% ao ano

# === Parte 3: Cálculo do valuation ===
if eps_atual:
    valor_justo = dcf_valuation(eps_atual, taxa_crescimento, taxa_desconto)
    print(f"Valuation estimado da ação {ticker_symbol}: R$ {valor_justo}")
else:
    print("Não foi possível calcular o valuation por falta de dados.")