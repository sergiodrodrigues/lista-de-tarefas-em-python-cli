# feito por sergiodrodrigues

import json
from pathlib import Path

# O ficheiro fica na mesma pasta que este programa.
FICHEIRO = Path(__file__).with_name("tarefas.json")


def carregar_tarefas():
    # Se já houver um ficheiro, recupera as tarefas guardadas.
    if FICHEIRO.exists():
        try:
            with FICHEIRO.open("r", encoding="utf-8") as ficheiro:
                tarefas_guardadas = json.load(ficheiro)

            if isinstance(tarefas_guardadas, list):
                return tarefas_guardadas

        except json.JSONDecodeError:
            print("O ficheiro de tarefas não está legível. Vou começar uma lista nova.")

    return []


def guardar_tarefas(tarefas):
    # Guarda a lista atual para continuar disponível na próxima execução.
    with FICHEIRO.open("w", encoding="utf-8") as ficheiro:
        json.dump(tarefas, ficheiro, ensure_ascii=False, indent=2)


tarefas = carregar_tarefas()

while True:
    print("\n1. Ver tarefas")
    print("2. Adicionar tarefa")
    print("3. Sair")

    escolha = input("Escolhe uma opção: ")

    if escolha == "1":
        if tarefas:
            # Numera as tarefas para serem mais fáceis de consultar.
            for numero, tarefa in enumerate(tarefas, start=1):
                print(f"{numero}. {tarefa}")
        else:
            print("Ainda não há tarefas.")

    elif escolha == "2":
        tarefa = input("Escreve a tarefa: ").strip()

        if tarefa:
            tarefas.append(tarefa)
            guardar_tarefas(tarefas)
            print("Tarefa adicionada e guardada!")
        else:
            print("A tarefa não pode estar vazia.")

    elif escolha == "3":
        print("Até à próxima!")
        break

    else:
        print("Opção inválida.")
