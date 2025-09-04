#Mensagem de boas-vindas
print('Bem-vindo a Fábrica de Camiseta do Matheus Paulino\n')

# Função que solicita o modelo da camiseta e retorna o valor
def escolha_modelo():
    while True:
        print("Entre com o modelo desejado\n"
        "MCS - Manga Curta Simples\n"
        "MLS - Manga Longa Simples\n"
        "MCE - Manga Curta Com Estampa\n"
        "MLE - Manga Longa Com Estampa")
        try:
            modelo = input('>>').strip().upper()  # remove espaços em branco e deixa em caixa alta
            if modelo =='MCS':
                return 1.80
            elif modelo == 'MLS':
                return  2.10
            elif modelo == 'MCE':
                return 2.90
            elif modelo == 'MLE':
                return 3.20
            else:
                print('Escolha inválida, entre com o modelo novamente.\n')
                continue
        # Tratamento genérico de erro
        except Exception as e:
            print(f'Alguma coisa deu errado: {e}')

# Função que recebe a quantidade e aplica o desconto conforme a regra
def num_camisetas():
    while True:
        try:
            num = int(input('Entre com o número de camisetas: '))
            if  num < 20:
                return 1.0 * num
            elif num >= 20 and num < 200:
                return 0.95 * num
            elif num >= 200 and num < 2000:
                return 0.93 * num
            elif num >= 2000 and num <= 20000:
                return 0.88 * num
            else:
                print('Não aceitamos tantas camisetas de uma vez.')
                print('Por favor, entre com o número de camisetas novamente.\n')
                continue
        # Se digitar algo que não seja número inteiro
        except ValueError:
            print('Erro ao entrar com valor.')

# Função que retorna o valor do frete conforme a escolha do usuário
def frete():
    while True:
        print("Escolha o tipo de frete\n"
                "1 - Frete por transportadora - R$ 100.00\n"
                "2 - Frete por sedex - R$ 200.00\n"
                "0 - Retirar o produto na fábrica R$ 0.00\n")
        try:
            op = int(input('>>'))
            if op == 1:
                return 100.0
            elif op == 2:
                return 200.0
            elif op == 0:
                return 0.0
            else:
                print('Opção inválida\n')
        # Digitar algo fora do padrão do input causará erro
        except ValueError:
            print('Erro ao escolher o frete.\n')

# Variáveis que recebem os dados retornados pelas funções
modelo = escolha_modelo()
numero_camiseta = num_camisetas()
frete = frete()

# Exibe o resultado final formatado
total = (modelo * numero_camiseta) + frete
print(f'Total: R$ {total} (Modelo: {modelo} * Quantidade(com desconto):'
      f' {numero_camiseta} + frete: {frete} )')
