# Controle Financeiro

Projeto de estudo em Python: controle financeiro feito do zero, passo a passo.

## O que o programa faz

- Cadastra lançamentos com descrição, valor, tipo (Entrada ou Saída), categoria e data automática
- Valida o tipo e o valor digitado
- Lista todos os lançamentos
- Calcula o saldo (entradas menos saídas)
- Filtra lançamentos por categoria
- Soma o total por categoria
- Salva os lançamentos em `lancamentos.json` e carrega ao abrir

## Menu

1. Cadastrar
2. Listar
3. Saldo
4. Filtrar por categoria
5. Total por categoria
6. Sair

## Como rodar

```bash
python main.py
```

## O que foi aprendido

- Variáveis e tipos
- `input()` e conversão com `float()`
- Condicionais (`if`/`elif`/`else`)
- Listas e `append()`
- Laços `while` e `for`
- Funções e `return`
- Tratamento de erros com `try`/`except`
- Dicionários
- Arquivos JSON (`json.dump` e `json.load`)
- List comprehension e `sum()`
- Datas com `datetime`
