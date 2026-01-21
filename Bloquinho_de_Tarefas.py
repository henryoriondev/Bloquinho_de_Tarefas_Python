import json

def carregar_tarefas():
    try:
        with open("tasks.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def salvar_tarefas(tarefas):
    with open("tasks.json", "w") as f:
        json.dump(tarefas, f, indent=4)

def gerenciador():
    tarefas = carregar_tarefas()
    
    while True:
        print("\n" + "-"*30)
        print("BLOQUINHO DE TAREFAS")
        print("-"*30)
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Concluir Tarefa (Check)")
        print("4. Deletar Tarefa")
        print("0. Sair e Salvar")
        
        opcao = input("\nEscolha: ")

        if opcao == "1":
            nome = input("O que precisa ser feito? ")
            tarefas.append({"tarefa": nome, "status": "pendente"})
            print("Tarefa adicionada.")

        elif opcao == "2":
            print("\nLISTA DE TAREFAS:")
            for i, t in enumerate(tarefas):
                status = "[CONCLUIDA]" if t["status"] == "concluida" else "[PENDENTE]"
                print(f"{i} - {status} {t['tarefa']}")

        elif opcao == "3":
            try:
                idx = int(input("Numero da tarefa concluida: "))
                tarefas[idx]["status"] = "concluida"
                print("Tarefa atualizada.")
            except (ValueError, IndexError):
                print("Erro: Digite um numero valido da lista.")

        elif opcao == "4":
            try:
                idx = int(input("Numero da tarefa para deletar: "))
                removida = tarefas.pop(idx)
                print(f"Tarefa '{removida['tarefa']}' removida.")
            except (ValueError, IndexError):
                print("Erro: Nao foi possivel remover. Verifique o numero digitado.")

        elif opcao == "0":
            salvar_tarefas(tarefas)
            print("Dados salvos. Encerrando programa.")
            break

gerenciador()