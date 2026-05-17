# Desafio 1 - Cálculo de Comissão de Vendedores

def calcular_comissao(nome, vendas):
    """
    Calcula a comissão de um vendedor com base no total de vendas.
    
    Regras:
    - Vendas até R$ 5.000: comissão de 5%
    - Vendas de R$ 5.001 a R$ 10.000: comissão de 8%
    - Vendas acima de R$ 10.000: comissão de 12%
    """
    if vendas <= 5000:
        percentual = 0.05
        faixa = "Faixa Bronze"
    elif vendas <= 10000:
        percentual = 0.08
        faixa = "Faixa Prata"
    else:
        percentual = 0.12
        faixa = "Faixa Ouro"

    comissao = vendas * percentual

    print(f"\n{'='*40}")
    print(f"Vendedor: {nome}")
    print(f"Total de vendas: R$ {vendas:,.2f}")
    print(f"Classificação: {faixa}")
    print(f"Percentual: {percentual*100:.0f}%")
    print(f"Comissão a receber: R$ {comissao:,.2f}")
    print(f"{'='*40}")

    return comissao


def main():
    print("=== SISTEMA DE CÁLCULO DE COMISSÃO ===\n")
    
    vendedores = [
        {"nome": "Ana Silva", "vendas": 4500.00},
        {"nome": "Carlos Souza", "vendas": 7800.00},
        {"nome": "Maria Oliveira", "vendas": 15000.00},
    ]

    total_comissoes = 0
    for v in vendedores:
        comissao = calcular_comissao(v["nome"], v["vendas"])
        total_comissoes += comissao

    print(f"\nTotal de comissões a pagar: R$ {total_comissoes:,.2f}")


if __name__ == "__main__":
    main()
