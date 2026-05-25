#!/usr/bin/env python3

import json
import os
from datetime import datetime, timedelta

ARQUIVO_TAREFAS = "tarefas.json"
ARQUIVO_CONCLUIDAS = "concluidas.json"

def carrega_tarefas():
	if not os.path.exists(ARQUIVO_TAREFAS):
		return []

	with open(ARQUIVO_TAREFAS, "r") as f:
		return json.load(f)

def salva_tarefas(tarefas):
	with open(ARQUIVO_TAREFAS, "w") as f:
		json.dump(tarefas, f, indent=4)

def carrega_tarefas_concluidas():
	if not os.path.exists(ARQUIVO_CONCLUIDAS):
		return []

	with open(ARQUIVO_CONCLUIDAS, "r") as f:
		return json.load(f)

def salva_tarefas_concluidas(tarefas):
	with open(ARQUIVO_CONCLUIDAS, "w") as f:
		json.dump(tarefas, f, indent=4) 

def tarefas_pendentes(tarefas):
	print("\n===Olá, Ygor! Confira suas tarefas para hoje!===\n")

	possuiTarefas = False

	for index, tarefa in enumerate(tarefas):
		if tarefa["completa"]:
			continue

		if tarefa["possui_prazo"]:
			print(f"[{index}] {tarefa['nome']} | Prazo: {tarefa['prazo']}")
			possuiTarefas = True

		else:
			print(f"[{index}] {tarefa['nome']}")
			possuiTarefas = True

	if not possuiTarefas:
		print("Nenhuma tarefa pendente.")

	print()

def adiciona_tarefa(tarefas):
	nome = input("Nome da tarefa: ")
	possui_prazo = input("Possui data limite? (s/n): ").lower() == "s"
	prazo = None

	if possui_prazo:
		prazo = input("Data (YYYY-MM-DD): ")

	tarefa = {
		"nome": nome,
		"completa": False,
		"possui_prazo": possui_prazo,
		"prazo": prazo
	}

	tarefas.append(tarefa)

	salva_tarefas(tarefas)


def edita_tarefa(tarefas):
	carrega_todas_tarefas(tarefas)

	indice = int(input("Índice da tarefa: "))
	
	if indice < 0 or indice >= len(tarefas):
		print("Índice inválido.\n")
		return

	tarefa = tarefas[indice]

	novo_nome = input(f"Novo nome ({tarefa['nome']}): ")

	if novo_nome:
		tarefa["nome"] = novo_nome

	if tarefa["possui_prazo"]:
		novo_prazo = input(f"Nova data limite ({tarefa['prazo']})? ")

		if novo_prazo:
			tarefa["prazo"] = novo_prazo

	salva_tarefas(tarefas)

	print("Tarefa editada com sucesso.\n")


def completa_tarefa(tarefas):
	carrega_todas_tarefas(tarefas)

	indice = int(input("Índice da tarefa: "))
	
	if indice < 0 or indice >= len(tarefas):
		print("Índice inválido.\n")
		return

	tarefas_concluidas = carrega_tarefas_concluidas()

	tarefa = tarefas.pop(indice)

	tarefa["completa"] = True
	tarefa["concluida_em"] = datetime.now().strftime(
		"%Y-%m-%d %H:%M:%S"
	)

	tarefas_concluidas.append(tarefas)

	salva_tarefas(tarefas)
	salva_tarefas_concluidas(tarefas_concluidas)

	print("Tarefa concluída. Parabéns!")


def adiar_tarefa(tarefas):
	carrega_todas_tarefas(tarefas)

	indice = int(input("Índice da tarefa: "))
	
	if indice < 0 or indice >= len(tarefas):
		print("Índice inválido.\n")
		return

	tarefa = tarefas[indice]

	if not tarefa["possui_prazo"]:
		print("Esta tarefa não possui data limite")
		return

	dias = int(input("Adiar em quantos dias?: "))
	
	prazo = datetime.strptime(
		tarefa["prazo"],
		"%Y-%m-%d"
	)

	nova_data = prazo + timedelta(days=dias)

	tarefa["prazo"] = nova_data.strftime("%Y-%m-%d")

	salva_tarefas(tarefas)

	print("Tarefa adiada com sucesso.")


def carrega_todas_tarefas(tarefas):
	print("\n===TAREFAS===\n")

	for indice, tarefa in enumerate(tarefas):

		if tarefa["completa"]:
			continue

		status = "X" if tarefa["completa"] else " "

		prazo = ""

		if tarefa["possui_prazo"]:
			prazo = f" - {tarefa['prazo']}"
			print(f"[{indice}] [{status}] {tarefa['nome']} | Prazo: {tarefa['prazo']}")

		else:
			print(f"[{indice}] [{status}] {tarefa['nome']}")

	print()


def menu():
	tarefas = carrega_tarefas()

	tarefas_pendentes(tarefas)

	while True:
		print("1 - Listar todas as tarefas")
		print("2 - Criar Nova tarefa")
		print("3 - Editar tarefa")
		print("4 - Concluir tarefa")
		print("5 - Adiar tarefa")
		print("0 - Sair")

		opcao = input("\nEscolha: ")

		if opcao == "1":
			carrega_todas_tarefas(tarefas)

		elif opcao == "2":
			adiciona_tarefa(tarefas)

		elif opcao == "3":
			edita_tarefa(tarefas)

		elif opcao == "4":
			completa_tarefa(tarefas)

		elif opcao == "5":
			adiar_tarefa(tarefas)

		elif opcao == "0":
			break

		else:
			print("Opção inválida.\n")


if __name__ == "__main__":
	menu()
		




























	










		








