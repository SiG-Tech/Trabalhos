def adicao(a, b):
    return a + b

def subtracao(a, b):
    return a - b

def multiplicacao(a, b):
    return a * b

def divisao(a, b):
    if b == 0:
        return 'Não foi possível realizar a divisão por 0'
    return a / b

def calculadora(operacao, a, b):
    if operacao == '+':
        return adicao(a, b)
    elif operacao == '-':
        return subtracao(a, b)
    elif operacao == '*':
        return multiplicacao(a, b)
    elif operacao == '/':
        return divisao(a, b)
    else:
        return 'Operação inválida'

while True:
    operacao = input('Digite a operação (+, -, *, /) ou "sair" para encerrar: ')
    if operacao.lower() == 'sair':
        break
    a = float(input('Digite o primeiro número: '))
    b = float(input('Digite o segundo número: '))
    resultado = calculadora(operacao, a, b)
    print('Resultado:', resultado)