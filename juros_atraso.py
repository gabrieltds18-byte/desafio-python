# Desafio 3 - Cálculo de Juros por Atraso

from datetime import date, timedelta


def calcular_juros(valor, data_vencimento, data_pagamento, taxa_diaria=0.001):
    """
    Calcula juros por atraso no pagamento.
    
    Parâmetros:
    - valor: valor original da dívida
    - data_vencimento: data limite para pagamento
    - data_pagamento: data em que o pagamento foi realizado
    - taxa_diaria: taxa de juros por dia (padrão: 0,1% ao dia)
    
    Regras:
    - Até 5 dias de atraso: juros simples
    - Acima de 5 dias: juros compostos + multa de 2%
    """
    dias_atraso = (data_pagamento - data_vencimento).days

    if dias_atraso <= 0:
        print(f"\n✅ Pagamento em dia! Sem juros.")
        print(f"Valor a pagar: R$ {valor:,.2f}")
        return valor

    if dias_atraso <= 5:
        juros = valor * taxa_diaria * dias_atraso
        multa = 0
        tipo = "Juros simples"
    else:
        juros = valor * ((1 + taxa_diaria) ** dias_atraso - 1)
        multa = valor * 0.02
        tipo = "Juros compostos + multa de 2%"

    total = valor + juros + multa

    print(f"\n{'='*45}")
    print(f"Valor original:      R$ {valor:>10,.2f}")
    print(f"Vencimento:          {data_vencimento.strftime('%d/%m/%Y')}")
    print(f"Pagamento:           {data_pagamento.strftime('%d/%m/%Y')}")
    print(f"Dias de atraso:      {dias_atraso} dias")
    print(f"Tipo de cálculo:     {tipo}")
    print(f"Juros:               R$ {juros:>10,.2f}")
    if multa > 0:
        print(f"Multa:               R$ {multa:>10,.2f}")
    print(f"{'-'*45}")
    print(f"Total a pagar:       R$ {total:>10,.2f}")
    print(f"{'='*45}")

    return total


def main():
    print("=== SISTEMA DE CÁLCULO DE JUROS POR ATRASO ===\n")

    casos = [
        {
            "descricao": "Pagamento em dia",
            "valor": 1500.00,
            "vencimento": date(2026, 5, 10),
            "pagamento": date(2026, 5, 10)
        },
        {
            "descricao": "3 dias de atraso (juros simples)",
            "valor": 1500.00,
            "vencimento": date(2026, 5, 10),
            "pagamento": date(2026, 5, 13)
        },
        {
            "descricao": "15 dias de atraso (juros compostos + multa)",
            "valor": 1500.00,
            "vencimento": date(2026, 5, 10),
            "pagamento": date(2026, 5, 25)
        },
    ]

    for caso in casos:
        print(f"\n📋 Caso: {caso['descricao']}")
        calcular_juros(caso["valor"], caso["vencimento"], caso["pagamento"])


if __name__ == "__main__":
    main()
