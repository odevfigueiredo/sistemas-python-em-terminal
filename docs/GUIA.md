# Python no terminal · Guia técnico

[← Apresentação](../README.md)

## Visão Geral

Este repositório reúne quatro sistemas completos desenvolvidos em Python para execução em terminal. Os projetos demonstram domínio de estruturas condicionais, laços de repetição, funções, listas, dicionários e controle de fluxo.

## Questão 1 – Plano de Saúde por Faixa Etária

Sistema que calcula o valor mensal de um plano de saúde com base na idade do cliente.

### Conceitos Aplicados

- Condicionais encadeadas (`if/elif`)
- Entrada e saída de dados
- Operações matemáticas

### Lógica

O valor base é multiplicado por um fator percentual definido por faixa etária.

## Questão 2 – Sistema de Pedidos de Pizzaria

Simula o atendimento de uma pizzaria permitindo múltiplos pedidos em sequência.

### Conceitos Aplicados

- Laço `while`
- Validação de entradas
- Acumulador de valores
- Estruturas de dados (`dict`)

### Lógica

O usuário escolhe sabor e tamanho, e o sistema soma os valores até o encerramento do pedido.

## Questão 3 – Sistema de Vendas de Madeireira

Calcula o valor total de um pedido de madeira considerando tipo, quantidade, desconto e transporte.

### Conceitos Aplicados

- Funções
- Tratamento de erros
- Regras de negócio
- Cálculo com desconto progressivo

### Lógica

Cada função é responsável por uma etapa do pedido, garantindo modularidade e clareza.

## Questão 4 – Sistema de Gerenciamento de Contatos

Aplicação CRUD em terminal para cadastro, consulta e remoção de contatos.

### Conceitos Aplicados

- Listas e dicionários
- Funções
- Identificadores únicos
- Cópia profunda (`deepcopy`)

### Lógica

O sistema mantém uma lista de contatos em memória, permitindo manipulação completa via menu.

## Como Executar
```bash
python questao1_plano_saude.py
python questao2_pizzaria.py
python questao3_madeireira.py
python questao4_contatos.py
```

## Testes

```bash
python -m unittest discover -s tests -v
```

## Autor

Jonatha Figueiredo

## Validação e evolução

Exercícios educacionais independentes. Execute com entradas fictícias; testar limites, texto inválido, valores negativos, encerramento e totais. A separação entre lógica e entrada/saída permitirá testes automatizados sem interação no terminal. Não usar dados pessoais reais no cadastro de contatos.
