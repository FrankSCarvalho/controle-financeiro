lancamentos = []

while True:
    descricao = input("Descrição: ")
    valor = float(input("Valor: "))
    tipo = input("Tipo (Entrada/Saída): ")

    if tipo == "Entrada" or tipo == "Saída":
        lancamentos.append([descricao, valor, tipo])
    else:
        print("Tipo inválido. Use Entrada ou Saída.")

    continuar = input("Cadastrar outro? (s/n): ")
    if continuar != "s":
        break

print("Lançamentos:")
for lancamento in lancamentos:
    print(lancamento)

saldo = 0
for l in lancamentos:
    if l[2] == "Entrada":
        saldo += l[1]
    else:
        saldo -= l[1]

print(f"Saldo: R$ {saldo}")
