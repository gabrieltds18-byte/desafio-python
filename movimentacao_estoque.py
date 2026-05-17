# Desafio 2 - Sistema de Movimentações de Estoque

estoque = {}


def adicionar_produto(nome, quantidade, preco):
    """Adiciona ou atualiza um produto no estoque."""
    if nome in estoque:
        estoque[nome]["quantidade"] += quantidade
        print(f"✅ Estoque atualizado: {nome} | +{quantidade} unidades")
    else:
        estoque[nome] = {"quantidade": quantidade, "preco": preco}
        print(f"✅ Produto cadastrado: {nome} | {quantidade} unidades | R$ {preco:.2f}")


def remover_produto(nome, quantidade):
    """Remove quantidade do estoque de um produto."""
    if nome not in estoque:
        print(f"❌ Produto '{nome}' não encontrado no estoque.")
        return

    if estoque[nome]["quantidade"] < quantidade:
        print(f"❌ Estoque insuficiente. Disponível: {estoque[nome]['quantidade']} unidades.")
        return

    estoque[nome]["quantidade"] -= quantidade
    print(f"✅ Saída registrada: {nome} | -{quantidade} unidades")

    if estoque[nome]["quantidade"] == 0:
        print(f"⚠️  Atenção: '{nome}' está sem estoque!")


def exibir_estoque():
    """Exibe todos os produtos no estoque."""
    print(f"\n{'='*50}")
    print(f"{'PRODUTO':<20} {'QTDE':>8} {'PREÇO':>10} {'TOTAL':>10}")
    print(f"{'-'*50}")

    if not estoque:
        print("Estoque vazio.")
    else:
        valor_total = 0
        for nome, dados in estoque.items():
            total = dados["quantidade"] * dados["preco"]
            valor_total += total
            print(f"{nome:<20} {dados['quantidade']:>8} {dados['preco']:>10.2f} {total:>10.2f}")
        print(f"{'-'*50}")
        print(f"{'Valor total em estoque:':>40} R$ {valor_total:,.2f}")

    print(f"{'='*50}\n")


def main():
    print("=== SISTEMA DE MOVIMENTAÇÕES DE ESTOQUE ===\n")

    # Entradas
    adicionar_produto("Notebook", 10, 3500.00)
    adicionar_produto("Mouse", 50, 89.90)
    adicionar_produto("Teclado", 30, 129.90)
    adicionar_produto("Monitor", 8, 1200.00)

    print("\n--- Estoque inicial ---")
    exibir_estoque()

    # Saídas
    remover_produto("Notebook", 3)
    remover_produto("Mouse", 20)
    remover_produto("Monitor", 10)  # Testa estoque insuficiente

    print("\n--- Estoque após movimentações ---")
    exibir_estoque()


if __name__ == "__main__":
    main()
