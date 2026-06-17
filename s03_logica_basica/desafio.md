# Desafio — Validador de Senha

## O problema

Você precisa criar um programa que valide a força de uma senha digitada pelo usuário.

## Regras

A senha é **forte** se atender **todas** estas condições:

1. Ter no mínimo 8 caracteres
2. Conter pelo menos uma letra maiúscula
3. Conter pelo menos uma letra minúscula
4. Conter pelo menos um número
5. Conter pelo menos um caractere especial (qualquer coisa que **não** seja letra ou número, ex: `@`, `#`, `!`, ` `, `ç` etc.)

Se a senha não for forte, o programa deve dizer **quais regras** ela não atende.

## O que o programa deve fazer

1. Pedir para o usuário digitar uma senha (use `input()`)
2. Verificar cada uma das 5 regras acima
3. Se todas forem atendidas, mostrar: `Senha forte!`
4. Se alguma falhar, mostrar uma lista das regras que falharam, uma por linha

## Exemplo de execução

```
Digite sua senha: abc123
Senha fraca. Regras que nao foram atendidas:
- Minimo de 8 caracteres
- Pelo menos uma letra maiuscula
- Pelo menos um caractere especial
```

```
Digite sua senha: Senha@123
Senha forte!
```

## Dica

Você vai precisar usar:
- `input()` para ler a senha
- `len()` para o tamanho
- `str.isupper()`, `str.islower()`, `str.isdigit()` podem ajudar
- `any()` combinado com um loop é útil para checar se "pelo menos um" caractere atende uma condição
- `if`, `else`, `for` para a lógica

## O que isso testa

- Variáveis e tipos (`str`, `int`, `bool`)
- `input()` e conversão
- Condicionais (`if`/`elif`/`else`)
- Loops (`for`)
- Funções nativas (`len`, `any`)
- Métodos de string (`.isupper()`, `.islower()`, `.isdigit()`)
- Lógica booleana (`and`, `or`, `not`)
- Pensar de forma modular (separe em funções ou pelo menos em blocos claros)

Boa sorte. Quando terminar, me avisa que eu avalio.
