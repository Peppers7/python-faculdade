# Função para pausar o sistema até o usuário pressionar Enter
def pressione_para_continuar():
    input('\nPressione Enter para continuar...')

# Função responsável por cadastrar um novo funcionário
def cadastrar_funcionario(id):
    print('-'*43)
    print('-'*10,'CADASTRAR FUNCIONÁRIO','-'*10)
    print(f'Id do funcionário: {id}') # mostra o id gerado automaticamente
    nome = input('Por favor entre com o nome do Funcionário: ')
    setor = input('Por favor entre com o setor do Funcionário: ')
    salario = float(input('Por favor entre com o salário do Funcionário: '))

    # Cria um dicionário com os dados preenchidos pelo usuário
    funcionario = {
        "id": id,
        "nome": nome,
        "setor": setor,
        "salario": salario
    }
    # Adiciona uma cópia do dicionário à lista principal de funcionários
    lista_funcionarios.append(funcionario.copy())

# Função para consultar dados dos funcionários
def consultar_funcionarios():
    while True:
        print('-' * 46)
        print('-' * 10, 'MENU CONSULTAR FUNCIONÁRIO', '-' * 10)
        print('Escolha a opção desejada:')
        print('1 - Consultar todos os Funcionários')
        print('2 - Consultar Funcionário por id')
        print('3 - Consultar Funcionários por setor')
        print('4 - Retornar')

        try:
            # variável de controle
            encontrado = False
            op = int(input('>>'))
            if op == 1:
                # Lista todos os funcionários cadastrados
                print('\nLista com todos funcionários cadastrados:')
                for i in lista_funcionarios:
                    # Exibe cada chave e valor do dicionário do funcionário
                    for chave, valor in i.items():
                        print(f'{chave}: {valor}')
                    print('-'*25)
                pressione_para_continuar()

            elif op == 2:
                # Consulta por ID
                try:
                    id_busca = int(input('\nInforme o id que deseja consultar: '))
                    for funcionario in lista_funcionarios:
                        if funcionario.get('id') == id_busca:
                            print('Funcionário encontrado:')
                            print(f'ID: {funcionario["id"]}')
                            print(f'Nome: {funcionario["nome"]}')
                            print(f'Setor: {funcionario["setor"]}')
                            print(f'Salário: {funcionario["salario"]}')
                            encontrado = True
                            break
                    if not encontrado:
                        print('Id inexistente')
                except ValueError:
                    print('Erro ao realizar consulta.')
                pressione_para_continuar()

            elif op == 3:
                # Consulta por setor
                try:
                    setor_busca = input('\nInforme o setor que deseja consultar: ')
                    for funcionario in lista_funcionarios:
                        if funcionario.get('setor', '').upper() == setor_busca.upper(): # upper coloca tudo em caixa alta
                            print(f'ID: {funcionario["id"]}')
                            print(f'Nome: {funcionario["nome"]}')
                            print(f'Setor: {funcionario["setor"]}')
                            print(f'Salário: {funcionario["salario"]}')
                            encontrado = True
                            print('-' * 25)
                    if not encontrado:
                        print('Setor não encontrado')
                except ValueError:
                    print('Erro ao realizar consulta.')
                pressione_para_continuar()

            elif op == 4:
                # Retorna ao menu principal
                print('Retornando....')
                pressione_para_continuar()
                return
            else:
                # Entrada numérica fora das opções
                print('Opção inválida')
                pressione_para_continuar()
                continue
        except ValueError:
            # Se o usuário digitar algo fora de numeros
            print('Erro ao realizar consulta.')
            pressione_para_continuar()

# Função responsável por remover um funcionário com base no ID
def remover_funcionario():
    try:
        # variável de controle
        encontrado = False
        id_remover= int(input('\nDigite o id do funcionário a ser removido: '))
        for funcionario in lista_funcionarios:
            if funcionario.get('id') == id_remover:
                lista_funcionarios.remove(funcionario)
                encontrado = True
                print('Funcionário removido com sucesso')
                break
        if not encontrado:
            print('Funcionário inexistente')
    except ValueError:
        print('Erro ao realizar consulta.')

# Programa principal
print('Bem-vindo à empresa do Matheus Paulino\n')

# Lista que armazenará os funcionários
lista_funcionarios = []
#id com meu RU
id_global = 5247212

# Laço principal do menu
while True:
    print('-' * 46)
    print('-' * 15, 'MENU PRINCIPAL', '-' * 15)
    print('Escolha a opção desejada:')
    print('1 - Cadastrar Funcionários')
    print('2 - Consultar Funcionário(s)')
    print('3 - Remover Funcionário')
    print('4 - Sair')

    try:
        op = int(input('>>'))
        #chama as funções dependendo da escolha
        if op == 1:
            cadastrar_funcionario(id_global)
            id_global += 1
            print('\nFuncionário cadastrado com sucesso!')
            pressione_para_continuar()
        elif op == 2:
            consultar_funcionarios()
        elif op == 3:
            remover_funcionario()
            pressione_para_continuar()
        elif op == 4:
            print('Saindo....')
            break
        else:
            print('Opção inválida')
            pressione_para_continuar()
    except ValueError:
        print('Erro. Tente novamente ')
        pressione_para_continuar()







