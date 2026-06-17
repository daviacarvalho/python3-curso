# Desafio — Jogo de Adivinhação

## O problema

Você vai criar um joguinho clássico: o computador "pensa" em um número e o jogador tenta adivinhar.

## Regras do jogo

1. O programa sorteia um número inteiro entre **1 e 50** (inclusivo)
2. O jogador tem **no máximo 7 tentativas** para adivinhar
3. A cada tentativa, o programa diz se o chute foi:
   - **maior** que o número secreto
   - **menor** que o número secreto
   - **igual** ao número secreto (acertou!)
4. Se o jogador acertar antes de acabar as tentativas, o jogo mostra quantas tentativas ele usou
5. Se as 7 tentativas acabarem sem acerto, o jogo revela qual era o número secreto

## O que o programa deve fazer

- Sortear o número no início (sem mostrar pro jogador)
- Repetir até o jogador acertar OU até acabarem as tentativas
- Validar a entrada: se o jogador digitar algo que não é número, ou um número fora do intervalo 1-50, pedir de novo **sem contar como tentativa**
- No final, mostrar uma mensagem adequada

## Exemplo de execução

```
Pensei em um numero de 1 a 50. Voce tem 7 tentativas.
Tentativa 1: 25
Maior!

Tentativa 2: 10
Menor!

Tentativa 3: 18
Maior!

Tentativa 4: 14
Acertou! Parabens, voce descobriu em 4 tentativas.
```

```
Pensei em um numero de 1 a 50. Voce tem 7 tentativas.
Tentativa 1: abc
Digite um numero valido entre 1 e 50!

Tentativa 1: 60
Digite um numero valido entre 1 e 50!

Tentativa 1: 12
...
(acabam as tentativas)

Suas 7 tentativas acabaram. O numero era 42.
```

## Dica

Você vai precisar usar:

- `import random` no topo do arquivo
- `random.randint(1, 50)` para sortear
- `input()` para ler o chute
- `try/except ValueError` para tratar entrada inválida
- Um loop (`while`) com contador de tentativas
- `if/elif/else` para comparar o chute com o número secreto
- `break` para sair do loop quando o jogador acertar

## O que isso testa

- Variáveis e tipos (`int`, `str`, `bool`)
- Importação de módulo (`random`)
- `input()` e conversão com `int()`
- Tratamento de erro (`try/except`)
- Loops com condição (`while`) e contador
- Condicionais (`if`/`elif`/`else`)
- `break` para controle de fluxo
- Pensar em **estado do jogo** (tentativas restantes, se já acertou ou não)

Boa sorte. Quando terminar, me manda o código e te dou o nível.
