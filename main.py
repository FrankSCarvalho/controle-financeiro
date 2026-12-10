lancamentos = []

descricao = input("Descrição: ")
valor = float(input("Valor: "))
tipo = input("Tipo (Entrada/Saída): ")

if tipo == "Entrada" or tipo == "Saída":
    lancamentos.append([descricao, valor, tipo])
    print(lancamentos)
else:
    print("Tipo inválido. Use Entrada ou Saída.")
