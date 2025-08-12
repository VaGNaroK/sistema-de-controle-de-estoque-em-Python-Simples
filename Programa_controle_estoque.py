# Sistema de Controle de Estoque.

# Exibe uma mensagem de boas-vindas na tela
print("========================================")
print("  Bem-vindo ao Sistema de Estoque       ")
print("           Eletronicos                  ")
print("========================================")

# Lista para armazenar os produtos como dicionários
estoque = []

# Variável para armazenar a escolha do usuário no menu
opcao = ""

# Tela contínua principal do programa (continua até o usuário escolher sair)
while opcao != "5":
    # Exibe o menu principal
    print("\n--- MENU PRINCIPAL ---")
    print("1 - Adicionar produto")
    print("2 - Atualizar produto")
    print("3 - Excluir produto")
    print("4 - Visualizar estoque")
    print("5 - Sair")
    
    # Pede para o usuário digitar a opção desejada
    opcao = input("Escolha uma opcão: ")
    
    # Opção 1: Adicionar produto1
    if opcao == "1":
        nome = input("Nome do produto: ")
        preco = float(input("Preço do produto: "))
        quantidade = int(input("Quantidade: "))
        # Cria um dicionário com as informações do produto
        produto = {"nome": nome, "preço": preco, "quantidade": quantidade}
        # Adiciona o produto na lista de estoque
        estoque.append(produto)
        print("Produto adicionado com sucesso!")
        
    # Opção 2: Atualizar produto
    elif opcao == "2":
        nome = input("Digite o nome do produto para atualizar: ")
        encontrado = False  # Controle para saber se o produto foi localizado
        for p in estoque:
            if p["nome"].lower() == nome.lower():
                p["preço"] = float(input("Novo preço: "))
                p["quantidade"] = int(input("Nova quantidade: "))
                print("Produto atualizado!")
                encontrado = True
        if not encontrado:
            print("Produto não encontrado.")
            
    # Opção 3: Excluir produto
    elif opcao == "3":
        nome = input("Digite o nome do produto para excluir: ")
        encontrado = False
        for p in estoque:
            if p["nome"].lower() == nome.lower():
                estoque.remove(p)
                print("Produto excluido!")
                encontrado = True
                break
        if not encontrado:
            print("Produto não encontrado.")
            
    # Opção 4: Visualizar estoque
    elif opcao == "4":
        if len(estoque) == 0:
            print("Estoque vazio.")
        else:
            print("\n--- ESTOQUE ---")
            for p in estoque:
                print("Nome:", p["nome"], "| Preço: R$", p["preço"], "| Quantidade:", p["quantidade"])
                
    # Opção 5: Sair do programa
    elif opcao == "5":
        print("Saindo do sistema!")
        
    # Caso o usuário digite uma opção inválida
    else:
        print("Opção inválida, tente novamente!")