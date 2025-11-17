tarefas = []


def adicionar_tarefa(lista_de_tarefas):
    titulo = input("Digite o título da tarefa: ")
    descricao = input("Digite a descrição da tarefa: ")
    prioridade = input("Digite a prioridade da tarefa (Ex: Alta, Média, Baixa): ")
    categoria = input("Digite a categoria da tarefa (Ex: Estudo, Trabalho): ")

    nova_tarefa = {
        "titulo": titulo,
        "descricao": descricao,
        "prioridade": prioridade,
        "categoria": categoria,
        "concluida": False
    }

    lista_de_tarefas.append(nova_tarefa)
    print(f"\n Tarefa {titulo} adicionada com sucesso!")    

def listar_tarefas(lista_de_tarefas):
    if not lista_de_tarefas:
        print("Nenhuma tarefa encontrada.")
        return
    else:
        for indice, tarefa in enumerate(lista_de_tarefas, start = 1):
            status = "Concluída" if tarefa["concluida"] else "Pendente"
        
            print(f"\n{indice}. Título: {tarefa['titulo']} ({tarefa['prioridade']})")
            print(f"   Descrição: {tarefa['descricao']}")
            print(f"   Categoria: {tarefa['categoria']}")
            print(f"   Status: {status}")

def alterar_status(lista_de_tarefas):
    listar_tarefas(lista_de_tarefas)
    if not lista_de_tarefas:
        return
    
    try:
        num_tarefa = int(input("\n Digite o número da tarefa que deseja marcar como concluída: "))
        if 1 <= num_tarefa <= len(lista_de_tarefas):
            indice = num_tarefa - 1
            lista_de_tarefas[indice]["concluida"] = True
            print(f"\n Tarefa {lista_de_tarefas[indice]["titulo"]} alterada para concluída. ")
        
        else:
            print("Número inválido. Nenhuma tarefa alterada.")
        
    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")


def filtrar_por_categoria(lista_de_tarefas):
    categoria_desejada = input("Digite a categoria que deseja filtrar: ").lower()
    
    tarefas_filtradas = [tarefa for tarefa in lista_de_tarefas if tarefa["categoria"].lower() == categoria_desejada]
    
    if not tarefas_filtradas:
        print(f"Nenhuma tarefa encontrada para a categoria '{categoria_desejada}'.")
    else:
        listar_tarefas(tarefas_filtradas)

while True:
    opcao = input(
        "\nEscolha uma opção:\n" \
        "1- Adicionar tarefa;\n" \
        "2- Listar tarefas;\n"
        "3- Alterar status;\n"
        "4 - Filtrar tarefas por categoria\n"
        "5 - Sair\n"
        "Digite uma opção:"
    )

    if opcao == "1":
        adicionar_tarefa(tarefas)
    elif opcao == "2":
        listar_tarefas(tarefas)
    elif opcao == "3":
        alterar_status(tarefas)
    elif opcao == "4":
        filtrar_por_categoria(tarefas)
    elif opcao == "5":
        print("Você escolheu sair.")
        break
    else:
        print("Opção inválida. Tente novamente.")
        continue