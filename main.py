# Mensagem de Boas vindas
print('Bem-vindo a Loja do Matheus Paulino')

# Entrada do valor do pedido e número de parcelas
valorDoPedido = float(input('Entre com o valor do pedido: '))
qtdParcelas = int(input("Entre com a quantidade de parcelas: "))

# Estrutura de decisão para calcular os juros
if (qtdParcelas < 4):
    juros = 0
elif(qtdParcelas >= 4 and qtdParcelas < 6):
    juros = 4/100
elif(qtdParcelas >= 6 and qtdParcelas < 9):
    juros = 8/100
elif(qtdParcelas >= 9 and qtdParcelas < 13):
    juros = 16/100
else:
    juros = 32/100

# Calculo do valor das parcelas
valorDaParcela = valorDoPedido * (juros + 1)/qtdParcelas

# saida dos dados
print(f"O valor das parcelas é de: R${valorDaParcela:.2f}" )
print(f"O valor Total das Parcelas é de: R${valorDaParcela*qtdParcelas:.2f}")