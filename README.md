# LISTA DE TAREFAS

Um programa simples de terminal, feito em Python, para adicionar e consultar tarefas. As tarefas ficam guardadas num ficheiro para continuarem disponíveis quando voltares a abrir o programa.

## REQUISITOS

É necessário ter Python 3 instalado.

## COMO EXECUTAR

Abre um terminal na pasta do projeto e executa:

`python` [`tarefas.py`](tarefas.py)

Em alguns sistemas, podes precisar de usar:

`python3` [`tarefas.py`](tarefas.py)

## COMO USAR

### Escolhe uma opção no menu:

1 — Ver as tarefas guardadas.

2 — Adicionar uma tarefa.

3 — Sair do programa.

Se `tarefas.json` ainda não existir, o programa começa com uma lista vazia e cria o ficheiro quando adicionares a primeira tarefa.

As tarefas são guardadas automaticamente em `tarefas.json`, na mesma pasta que `tarefas.py`. Não elimines esse ficheiro se quiseres manter a tua lista.

## ESTRUTURA DO PROJETO

`tarefas.py`       Programa principal

`README.md`       Este ficheiro de instruções

`tarefas.json`     Ficheiro criado pelo programa para guardar as tarefas

 
