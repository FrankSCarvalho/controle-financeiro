import json


def calcular_saldo(lancamentos):
    saldo = 0
    for l in lancamentos:
        if l["tipo"] == "Entrada":
            saldo += l["valor"]
        else:
            saldo -= l["valor"]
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
    print("5 - Sair")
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
        if tipo == "Entrada" or tipo == "Saída":
            lancamentos.append({"descricao": descricao, "valor": valor, "tipo": tipo, "categoria": categoria})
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
        filtrados = [l for l in lancamentos if l.get("categoria") == categoria]
        print("Filtrados:")
        for lancamento in filtrados:
            print(lancamento)
    elif opcao == "5":
        break
    else:
        print("Opção inválida.")

with open("lancamentos.json", "w") as f:
    json.dump(lancamentos, f)
