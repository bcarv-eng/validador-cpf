# Validador de CPF

Implementação em Python do algoritmo utilizado pela Receita Federal para validação dos dígitos verificadores do Cadastro de Pessoa Física (CPF). O projeto tem como finalidade demonstrar raciocínio lógico, manipulação de strings e aplicação de estruturas de repetição e decisão.

## Funcionamento do algoritmo

O processo de validação ocorre em duas etapas:

1. **Primeiro dígito verificador**: os 9 primeiros dígitos são multiplicados por uma sequência decrescente de 10 a 2. O resultado da soma é utilizado para calcular o resto da divisão por 11. O primeiro dígito verificador é `11 - resto` (se for maior ou igual a 10, assume-se 0).

2. **Segundo dígito verificador**: o mesmo procedimento é repetido, incluindo o primeiro dígito verificador recém-calculado e utilizando multiplicadores de 11 a 2.

O CPF é considerado válido se os dígitos calculados coincidirem com os fornecidos.

## Como executar
python validador_cpf.py

O programa solicitará a entrada de um número de CPF (com ou sem pontuação) e exibirá o resultado da validação.

## Autora

**Barbara Carvalho**  
[LinkedIn](https://linkedin.com/in/bcarv-eng)
