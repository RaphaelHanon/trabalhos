# ATIVIDADE ADS PYTHHON

# 1
num = int(input("Digite um número: "))
if num >= 0:
    print("Positivo")
else:
    print("Negativo")

# 2
num = int(input("Digite um número: "))
print("Dobro:", num * 2)

# 3
valor = input("Digite algo: ")
print("Valor digitado:", valor)
print("Tipo:", type(valor))

# 4
num = int(input("Digite um número: "))
if num % 2 == 0:
    print("Par")
else:
    print("Ímpar")

# 5
num = int(input("Digite um número: "))
print("Triplo:", num * 3)

# 6
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
if num1 > num2:
    print("Maior:", num1)
else:
    print("Maior:", num2)

# 7
num = int(input("Digite um número: "))
if num > 10:
    print("Maior que 10")
else:
    print("Menor ou igual a 10")

# 8
num = int(input("Digite um número: "))
if num > 0:
    print("Raiz aproximada:", num ** 0.5)
else:
    print("Número inválido")

# 9
num = float(input("Digite um número: "))
print("Metade:", num / 2)

# 10
num = int(input("Digite um número: "))
if num >= 0 and num <= 10:
    print("Dentro do intervalo")
else:
    print("Fora do intervalo")

# 11
num = int(input("Digite um número: "))
if num % 2 == 0 and num > 0:
    print("Par positivo")
elif num % 2 == 0 and num < 0:
    print("Par negativo")
else:
    print("Ímpar")

# 12
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
print("Soma:", num1 + num2)
if num1 > num2:
    print("Maior:", num1)
elif num2 > num1:
    print("Maior:", num2)
else:
    print("São iguais")

# 13
num = int(input("Digite um número: "))
if num > 100:
    print("Metade:", num / 2)
else:
    print("Dobro:", num * 2)

# 14
num = int(input("Digite um número: "))
if num % 3 == 0:
    print("Múltiplo de 3")
else:
    print("Não é múltiplo de 3")

# 15
num = int(input("Digite um número: "))
if num >= 10 and num <= 20:
    print("Dentro")
else:
    print("Fora")

# 16
valor = input("Digite algo: ")
print("Tipo:", type(valor))
num = int(valor)
print("Quadrado:", num ** 2)

# 17
idade = int(input("Digite sua idade: "))
if idade < 18:
    print("Menor de idade")
elif idade < 60:
    print("Adulto")
else:
    print("Idoso")

# 18
num = int(input("Digite um número: "))
if num == 0:
    print("Neutro")
elif num % 2 == 0 and num > 0:
    print("Par positivo")
elif num % 2 == 0 and num < 0:
    print("Par negativo")
elif num % 2 != 0 and num > 0:
    print("Ímpar positivo")
else:
    print("Ímpar negativo")

# 19
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
if num1 == num2:
    print("São iguais")
else:
    print("Diferença:", num1 - num2)

# 20
num = int(input("Digite um número: "))
if num >= 0 and num <= 100:
    print("Dentro do intervalo")
else:
    print("Fora do intervalo:", num)

# 21
num = int(input("Digite um número: "))
if num > 0:
    if num % 2 == 0 and num % 3 == 0:
        print("Múltiplo de 2 e 3")
    else:
        print("Não atende")
else:
    print("Número inválido")

# 22
num = int(input("Digite um número: "))
if num > 10:
    print("Alto")
else:
    print("Baixo")

# 23
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))
n3 = int(input("Digite o terceiro número: "))

r1 = n1 % 3
r2 = n2 % 3
r3 = n3 % 3

if r1 >= r2 and r1 >= r3:
    maior = r1
    if r2 >= r3:
        meio = r2
        menor = r3
    else:
        meio = r3
        menor = r2
elif r2 >= r1 and r2 >= r3:
    maior = r2
    if r1 >= r3:
        meio = r1
        menor = r3
    else:
        meio = r3
        menor = r1
else:
    maior = r3
    if r1 >= r2:
        meio = r1
        menor = r2
    else:
        meio = r2
        menor = r1

print("Ordem decrescente:", maior, meio, menor)

# 24
num = int(input("Digite um número: "))
if num >= 1 and num <= 100:
    if num % 2 == 0:
        print("Par no intervalo")
    else:
        print("Ímpar no intervalo")
else:
    print("Fora do intervalo")

# 25
valor = input("Digite algo: ")
print("Tipo:", type(valor))
num = float(valor)
print("Resultado:", num / 2)

# 26
num = int(input("Digite um número: "))
if num > 0:
    if num < 10:
        print("Pequeno")
    elif num <= 100:
        print("Médio")
    else:
        print("Grande")
else:
    print("Negativo ou zero")

# 27
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

if num1 > 0 and num2 > 0:
    print("Soma:", num1 + num2)
else:
    print("Produto:", num1 * num2)

# 28
valor = input("Digite algo: ")
print("Tipo:", type(valor))
num = float(valor)

if num == int(num):
    print("Dobro:", int(num) * 2)
else:
    print("Metade:", num / 2)

# 29
num = int(input("Digite um número: "))
if num % 5 == 0:
    if num > 50:
        print("Múltiplo alto")
    else:
        print("Múltiplo baixo")
else:
    print("Não é múltiplo")

# 30
num = int(input("Digite um número: "))
if num % 2 == 0:
    if num > 100:
        print("Par alto")
    else:
        print("Par baixo")
else:
    print("Ímpar")