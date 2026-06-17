# IMC 

nome = 'Davi Carvalho'
altura = 1.80
peso = 72
imc = peso / altura ** 2

# f-strings
linha_1 = f'{nome} tem {altura:.2f} de altura'
print(linha_1)

linha_2 = f'pesa {peso} quilos, e seu IMC é {imc:.2f}'
print(linha_2)

# Outro tipo de formatação
a = 'AAAAA'
b = 'BBBBB'
c = 1.1

string = 'a={nome1} b={nome2} c={nome3:.2f} a+b={nome4}'
formato = string.format(
    nome1=a,
    nome2=b,
    nome3=c,
    nome4=a+b
)
print(formato)