import random

numero_computador = random.randint(1, 50)
numero_jogador = 0
tentativas = 0
max_tentativas = 7
acertou = False

while tentativas < max_tentativas:
   try:
      numero_jogador = int(input("Digite um número entre 1 e 50: "))
   except ValueError:
      print("Digite um número válido entre 1 e 50!")
      continue

   # Validação de faixa
   if numero_jogador < 1 or numero_jogador > 50:
      print("Digite um número válido entre 1 e 50!")
      continue

   tentativas += 1

   if numero_jogador == numero_computador:
      print(f"Parabéns! Você acertou em {tentativas} tentativas")
      acertou = True
      break
   elif numero_jogador > numero_computador:
      print("O número secreto é menor")
   else:
      print("O número secreto é maior")

if not acertou:
   print(f"Suas {max_tentativas} tentativas acabaram. O número era {numero_computador}.")
