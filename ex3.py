def main():
    lista_medicamentos = []

    while True:
        print('1- Registrar medicamento')
        print('2- Exibir medicamento')
        print('3- Atualizar medicamento')
        print('4- Remover medicamento')
        print('0- Sair')
        opc = int(input('Escolha uma das opções acima: \n'))

        if (opc >= 0 and opc <= 4):
            if(opc == 1):
                registrar(lista_medicamentos)
            elif(opc == 2):
                exibir(lista_medicamentos)
            elif(opc == 3):
                atualizar(lista_medicamentos)
            elif(opc == 4):
                remover(lista_medicamentos)
            else:
                print('Encerrando sistema!') 
                break       

def buscar_codigo(lista_medicamentos, codigo):
    indice = -1
    for i in range(len(lista_medicamentos)):
        if (lista_medicamentos[i]['Codigo'] == codigo):
            indice = i
    return indice
    
def registrar(lista_medicamentos):
    try:
        codigo = int(input('Código: '))
        indice = buscar_codigo(lista_medicamentos, codigo)
        while (indice != -1):
            codigo = int(input('Este código já está sendo utilizado! Tente outro: '))
            indice = buscar_codigo(lista_medicamentos, codigo)
        descricao = input('Descrição: ')
        indicacao = input('Indicação: ')
        preco_c = float(input('Preço de Compra: '))
        preco_v = float(input('Preço de Vende: '))
    except ValueError:
        print('Os campos: código, preço_compra e preço_venda devem conter valores numéricos!')
    else:
        medicamento = {
            'Codigo': codigo,
            'Descriçao': descricao,
            'Indicaçao': indicacao,
            'Preço_Compra': preco_c,
            'Preço_Venda': preco_v
        }
        lista_medicamentos.append(medicamento)
        print('Medicamento registrado!')

def exibir(lista_medicamentos):
    codigo_exibir = int(input('Digite o código do medicamento que deseja exibir: '))
    indice = buscar_codigo(lista_medicamentos, codigo_exibir)
    if (indice != -1):
        for chave, valor in lista_medicamentos[indice].items():
            print(f'{chave}: {valor}')
    else:
        print('Medicamento não encontrado!')

def atualizar(lista_medicamentos):
    codigo_att = int(input('Digite o código do medicamento que deseja atualizar: '))
    indice = buscar_codigo(lista_medicamentos, codigo_att)
    if(indice != -1):
        try:
            print(f'Descrição: {lista_medicamentos[indice]['Descriçao']}')
            descricao = input('Nova descrição: ')
            print(f'Indicação: {lista_medicamentos[indice]['Indicaçao']}')
            indicacao = input('Nova indicação: ')
            print(f'Preço de Compra: {lista_medicamentos[indice]['Preço_Compra']}')
            preco_c = float(input('Novo preço de compra: '))
            print(f'Preço de Venda: {lista_medicamentos[indice]['Preço_Venda']}')
            preco_v = float(input('Novo preço de venda: '))
        except ValueError:
            print('Os campos: preço_compra e preço_venda devem conter valores numéricos!')
        else:
            lista_medicamentos[indice]['Descriçao'] = descricao
            lista_medicamentos[indice]['Indicaçao'] = indicacao
            lista_medicamentos[indice]['Preço_Compra'] = preco_c
            lista_medicamentos[indice]['Preço_Venda'] = preco_v
            print('Medicamento atualizado!')
    else:
        print('Medicamento não encontrado!')

def remover(lista_medicamentos):
    codigo_remover = int(input('Digite o código do medicamento que deseja remover: '))
    indice = buscar_codigo(lista_medicamentos, codigo_remover)
    if(indice != -1):
        lista_medicamentos.pop(indice)
        print('Medicamento removido!')
    else:
        print('Medicamento não encontrado!')

if (__name__ == '__main__'):
    main()