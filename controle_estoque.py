# PROJETO — Sistema de Controle de Estoque

# Projeto dedicado a aprimorar minhas habilidades usando dicionários.

estoque = {}

def Cadastrar_produto(estoque):
    
    while True:
        nome_produto = input("Digite o nome do produto: ").strip().lower()

        if nome_produto == 'sair':
            break

        if nome_produto in estoque:
            print(f'{nome_produto} já existe no estoque')
            continue
        
        try:
            preco_produto = float(input("Digite o preço: "))

            if preco_produto <= 0:
                print('O preço deve ser positivo')
                continue

            quantidade = int(input("Digite a quantidade: "))

            if quantidade < 0:
                print('A quantidade deve ser positiva')
                continue

        except ValueError:
            print('Valor inválido, use números')

        estoque[nome_produto] = {
            'quantidade': quantidade,
            'preço': preco_produto
        }

        print(f'✅ "{nome_produto}" cadastrado com sucesso!')
 
# --------------------------------------------------------------------------------------------------------------------

def Remover_produto(estoque):
    if len(estoque) > 0:
        produto = input('Digite o item que quer remover: ').lower()
        if produto in estoque:
            del estoque[produto]
            print('Produto removido!')
        else:
            print('Produto não encontrado!')
    else:
        print('Estoque vazio! ')

# --------------------------------------------------------------------------------------------------------------------

def Atualizar_quantidade(estoque):
    nome = input('Nome do produto: ').lower()

    if nome in estoque:
        try:
           nova_qtd = int(input('Nova quantidade: '))
           if nova_qtd < 0:
                print("Quantidade não pode ser negativa!")
                return
           
           estoque[nome]['quantidade'] = nova_qtd
           print(f"Quantidade de '{nome}' atualizada para {nova_qtd}")
        except ValueError:
            print('Quantidade inválida.')
    else:
        print(f"'{nome}' não encontrado no estoque.")

# --------------------------------------------------------------------------------------------------------------------

def Listar_estoque(estoque):
    
    print("📋 LISTA COMPLETA DO ESTOQUE")

    if not estoque:
        print("Estoque vazio.")
        return
    
    total_geral = 0
    total_itens = 0
    
    for produto, dados in estoque.items():
        quantidade = dados['quantidade']
        preco = dados['preço']  
        total = quantidade * preco
        
        total_geral += total
        total_itens += quantidade
        
        print(f"\n {produto.title()}")
        print(f"   Quantidade: {quantidade:>5} unidades")
        print(f"   Preço unitário: R$ {preco:>8.2f}")
        print(f"   Valor total:    R$ {total:>8.2f}")
        print(f"   {'─'*40}")
    
    print("\n" + "="*50)
    print(f"RESUMO GERAL:")
    print(f"   Total de produtos diferentes: {len(estoque)}")
    print(f"   Total de itens em estoque: {total_itens}")
    print(f"   Valor total do estoque: R$ {total_geral:.2f}")
    print("="*50)
# --------------------------------------------------------------------------------------------------------------------

def menu():
    while True:
        print("\nControle de Estoque")
        print("1. Adicionar produto")
        print("2. Remover produto")
        print("3. Atualizar quantidade")
        print("4. Listar estoque")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == '1':
            Cadastrar_produto(estoque)  
        elif opcao == '2':
            Remover_produto(estoque)
        elif opcao == '3':
            Atualizar_quantidade(estoque)
        elif opcao == '4':
            Listar_estoque(estoque)
        elif opcao == '5':
            print("Encerrando...")
            break
        else: 
            print("Opção inválida.")

if __name__ == "__main__":
    menu()