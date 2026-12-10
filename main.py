import json
from datetime import date


def calcular_saldo(lancamentos):
    saldo = 0
    for lancamento in lancamentos:
        if lancamento["tipo"] == "Entrada":
            saldo += lancamento["valor"]
        else:
            saldo -= lancamento["valor"]
    return saldo


try:
    with open("lancamentos.json") as f:
        lancamentos = json.load(f)
except FileNotFoundError:
    lancamentos = []

while True:
    print("1 - Cadastrar")
    print("2 - Listar")
    print("3 - Saldo")
    print("4 - Filtrar por categoria")
    print("5 - Total por categoria")
    print("6 - Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        descricao = input("Descrição: ")
        try:
            valor = float(input("Valor: "))
        except ValueError:
            print("Valor inválido.")
            continue
        tipo = input("Tipo (Entrada/Saída): ")
        categoria = input("Categoria: ")
        data = date.today().strftime("%d/%m/%Y")
        if tipo == "Entrada" or tipo == "Saída":
            lancamentos.append({"descricao": descricao, "valor": valor, "tipo": tipo, "categoria": categoria, "data": data})
            print("Lançamento cadastrado!")
        else:
            print("Tipo inválido. Use Entrada ou Saída.")
    elif opcao == "2":
        print("Lançamentos:")
        for lancamento in lancamentos:
            print(lancamento)
    elif opcao == "3":
        saldo = calcular_saldo(lancamentos)
        print(f"Saldo: R$ {saldo}")
    elif opcao == "4":
        categoria = input("Categoria para filtrar: ")
        filtrados = [lancamento for lancamento in lancamentos if lancamento.get("categoria") == categoria]
        print("Filtrados:")
        for lancamento in filtrados:
            print(lancamento)
    elif opcao == "5":
        categoria = input("Categoria para somar: ")
        total = sum(lancamento["valor"] for lancamento in lancamentos if lancamento.get("categoria") == categoria)
        print(f"Total em {categoria}: R$ {total}")
    elif opcao == "6":
        break
    else:
        print("Opção inválida.")

with open("lancamentos.json", "w") as f:
    json.dump(lancamentos, f)
