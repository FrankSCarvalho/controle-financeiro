descricao = input("Descrição: ")
valor = float(input("Valor: "))
tipo = input("Tipo (Entrada/Saída): ")

if tipo == "Entrada" or tipo == "Saída":
    print(descricao)
    print(valor)
    print(tipo)
else:
    print("Tipo inválido. Use Entrada ou Saída.")
