# Boas vindas e lista do cardápio
print('-'*6, 'Bem-vindo a Loja de Marmitas do Matheus Paulino','-'*6)
print('-'*26,'Cardápio','-'*25)
print('-'*61)
print('-'*3+ '|  Tamanho |'+'  Bife Acebola(BA) |'+'  Filé de Frango(FF)  |'+'-'*3)
print('-'*3+ '|     P    |'+'      R$ 16.00     |'+'        R$ 15.00      |'+'-'*3)
print('-'*3+ '|     M    |'+'      R$ 18.00     |'+'        R$ 17.00      |'+'-'*3)
print('-'*3+ '|     G    |'+'      R$ 22.00     |'+'        R$ 21.00      |'+'-'*3)
print('-'*61)


soma = 0.0 #soma inicia com zero para calcular corretamente
validar = True #variável de controle para encerrar programa
#Loop principal(repete até o cliente não quiser mais)
while True:
    while True:
        sabor = input('\nEntre com sabor desejado(BA/FF): ').upper() #upper transforma qualquer letra em maiúsculo
        if sabor == 'BA':
            nome_sabor = "Bife Acebola"
        elif sabor == 'FF':
            nome_sabor = "Filé de Frango"
        else:
            print('Sabor inválido. Tente novamente!')
            continue
        tamanho = input('Entre com o tamanho desejado(P/M/G): ').upper()
        #Estrutura de decisão para saber o tamanho
        if tamanho == 'P':
            break
        elif tamanho == 'M':
            break
        elif tamanho == 'G':
            break
        else:
            print('Tamanho inválido. Tente novamente!')
            continue

    #Estrutura de decisão preço
    if sabor == 'BA':
        if tamanho == 'P':
            valor = 16.00
            soma += valor
        elif tamanho == 'M':
            valor = 18.00
            soma += valor
        else:
            valor = 22.00
            soma += valor
    else:
        if tamanho == 'P':
            valor = 15.00
            soma += valor
        elif tamanho == 'M':
            valor = 17.00
            soma += valor
        else:
            valor = 21.00
            soma += valor
    print(f'Você pediu um {nome_sabor} do tamanho {tamanho}: R$ {valor:.2f}')

    while True:
        continuar = input('Deseja mais alguma coisa(S/N)? ').upper()
        if continuar == 'S':
            break
        elif continuar == 'N':
            validar = False
            print(f'Valor total a ser pago: R$ {soma}')
            break
        else:
            print('Opção inválida!')
            continue






