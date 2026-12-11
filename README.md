# Controle Financeiro

Projeto de estudo em Python: controle financeiro feito do zero, passo a passo.

## O que o programa faz

- Cadastra lançamentos com descrição, valor, tipo (Entrada ou Saída), categoria e data automática
- Sugere a categoria automaticamente pela descrição (por exemplo, "mercado" sugere Alimentação); basta apertar Enter para aceitar
- Valida o tipo e o valor digitado
- Lista todos os lançamentos
- Calcula o saldo (entradas menos saídas)
- Filtra lançamentos por categoria
- Soma o total por categoria
- Salva os lançamentos em um banco de dados SQLite (`financas.db`) e carrega ao abrir

## Arquivos

- `main.py` — programa principal, com o menu e o cadastro
- `banco.py` — conexão com o SQLite e as funções do banco: `inserir_lancamento()`, `listar_lancamentos()`, `filtrar_por_categoria()`, `total_por_categoria()` e `calcular_saldo()`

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

Na primeira execução, o programa cria o arquivo `financas.db` com a tabela `lancamentos`.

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
- SQLite: `sqlite3`, `CREATE TABLE`, `INSERT`, `SELECT`, `WHERE`, `SUM()`, `fetchall()` e `fetchone()`
- Organização em módulos: importar funções de outro arquivo com `from banco import ...`
