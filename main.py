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
    descricao = input("Descrição: ")
    try:
        valor = float(input("Valor: "))
    except ValueError:
        print("Valor inválido.")
        continue
    tipo = input("Tipo (Entrada/Saída): ")

    if tipo == "Entrada" or tipo == "Saída":
        lancamentos.append({"descricao": descricao, "valor": valor, "tipo": tipo})
    else:
        print("Tipo inválido. Use Entrada ou Saída.")

    continuar = input("Cadastrar outro? (s/n): ")
    if continuar != "s":
        break

print("Lançamentos:")
for lancamento in lancamentos:
    print(lancamento)

saldo = calcular_saldo(lancamentos)
print(f"Saldo: R$ {saldo}")

with open("lancamentos.json", "w") as f:
    json.dump(lancamentos, f)
