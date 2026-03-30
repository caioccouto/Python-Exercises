def main():
    
    lista_funcionarios = []

    while True:
        print('\n1- Registrar funcionário')
        print('2- Exibir funcionário')
        print('3- Atualizar funcionário')
        print('4- Remover funcionário')
        print('5- Sair')

        opc = int(input('Escolha uma das opções acima (1-5): \n'))

        if (opc >= 1 and opc <= 5):
            if (opc == 1):
                registrar(lista_funcionarios)
            elif (opc == 2):
                exibir(lista_funcionarios)
            elif (opc == 3):
                alterar(lista_funcionarios)
            elif (opc == 4):
                remover(lista_funcionarios)
            else:
                print('Encerrando sistema!')
                break
        else:
            print('Opção inválida!')                    



def buscar_codigo(lista_funcionarios, codigo_busca):
    indice = -1
    for i in range(len(lista_funcionarios)):
        if lista_funcionarios[i]['Codigo'] == codigo_busca:
            indice = i
    return (indice)


def registrar(lista_funcionarios):
    try:
        codigo = int(input("Código: "))

        indice = buscar_codigo(lista_funcionarios, codigo)
        while (indice != -1):
            codigo = int(input('O código digitado já foi registrado! Tente outro: '))
            indice = buscar_codigo(lista_funcionarios, codigo)

        nome = input('Nome: ')
        idade = int(input('Idade: '))
        salario = float(input('Salário: '))
    except ValueError:
        print('O código, idade e salário devem conter valores numéricos!')
    else:
        funcionario = {
            'Codigo': codigo,
            'Nome': nome,
            'Idade': idade,
            'Salario': salario
        }

        lista_funcionarios.append(funcionario)
        print('Novo funcionário registrado!')


def exibir(lista_funcionarios):
    codigo_exibir = int(input('Digite o código do funcionário que deseja exibir: '))
    indice = buscar_codigo(lista_funcionarios, codigo_exibir)
    if (indice != -1):
        for chave, valor in lista_funcionarios[indice].items():
            print(f'{chave}: {valor}')
    else:
        print('Funcionário não encontrado!')


def alterar(lista_funcionarios):
    codigo_alterar = int(input('Digite o código do funcionário que deseja alterar: '))
    indice = buscar_codigo(lista_funcionarios, codigo_alterar)
    if (indice != -1):
        try:
            print(f'Nome: {lista_funcionarios[indice]['Nome']}')
            nome = input('Novo nome: ')
            print(f'Idade: {lista_funcionarios[indice]['Idade']}')
            idade = int(input('Nova idade: '))
            print(f'Salário: {lista_funcionarios[indice]['Salario']}')
            salario = float(input('Novo salário: '))
        except ValueError:
            print('Idade e salário devem conter valores numéricos!')
        else:
            lista_funcionarios[indice]['Nome'] = nome
            lista_funcionarios[indice]['Idade'] = idade
            lista_funcionarios[indice]['Salario'] = salario
            print('Dados alterados!')
    else:
        print('Funcionário não encontrado!')        


def remover(lista_funcionarios):
    codigo_remover = int(input('Digite o código do funcionário que deseja remover:'))
    indice = buscar_codigo(lista_funcionarios, codigo_remover)
    if (indice != -1):
        lista_funcionarios.pop(indice)
        print('Funcionário removido!')
    else:
        print('Funcionário não encontrado!')

if (__name__ == "__main__"):
    main()