import json

def main():
    lista_carros = []

    while True:
        print('1- Registrar carro')
        print('2- Exibir carro')
        print('3- Atualizar carro')
        print('4- Remover carro')
        print('5- Exportar dados para um arquivo JSON')
        print('6- Importar dados de um arquivo JSON')
        print('7- Sair')
        opc = int(input('Escolha uma das opções acima (1-7): '))

        if (opc >= 1 and opc <= 7):
            if (opc == 1):
                inserir(lista_carros)
            elif (opc == 2):
                exibir(lista_carros)
            elif(opc == 3):
                atualizar(lista_carros)
            elif(opc == 4):
                remover(lista_carros)
            elif(opc == 5):
                exportarJson(lista_carros)
            elif(opc == 6):
                importarJson(lista_carros)
            else:
                print('Encerrando sistema...')
                break
        else:
            print('Opção inválida!')            


def buscar_codigo(lista_carros, codigo_busca):
    indice = -1
    for i in range(len(lista_carros)):
        if (lista_carros[i]['Codigo'] == codigo_busca):
            indice = i
    return indice

def inserir(lista_carros):
    try:
        codigo = int(input('Código: '))
        indice = buscar_codigo(lista_carros, codigo)
        while (indice != -1):
            codigo = int(input('Esse código já está registrado! Tente outro: '))
            indice = buscar_codigo(lista_carros, codigo)
        marca = input('Marca: ')
        modelo = input('Modelo: ')
        ano = int(input('Ano: '))
    except:
        print('Código e Ano devem conter valor numérico!')
    else:
        carro = {
            'Codigo': codigo,
            'Marca': marca,
            'Modelo': modelo,
            'Ano': ano
        }

        lista_carros.append(carro)
        print('Novo carro registrado!')

def exibir(lista_carros):
    codigo_exibir = int(input('Digite o código do carro que deseja exibir: '))
    indice = buscar_codigo(lista_carros, codigo_exibir)
    if (indice != -1):
        for chave, valor in lista_carros[indice].items():
            print(f'{chave}: {valor}')
    else:
        print('Carro não encontrado!')

def atualizar(lista_carros):
    codigo_att = int(input('Digite o código do carro que deseja atualizar: '))  
    indice = buscar_codigo(lista_carros, codigo_att)
    if (indice != -1):
        try:
            print(f'Marca: {lista_carros[indice]['Marca']}')
            marca = input('Nova marca: ')
            print(f'Modelo: {lista_carros[indice]['Modelo']}')
            modelo = input('Novo modelo: ')
            print(f'Ano: {lista_carros[indice]['Ano']}')
            ano = int(input('Novo ano: '))
        except:
            print('Ano deve conter valor numérico!')
        else:
            lista_carros[indice]['Marca'] = marca
            lista_carros[indice]['Modelo'] = modelo
            lista_carros[indice]["Ano"] = ano
            print('Carro atualizado!')
    else:
        print('Carro não encontrado!')        

def remover(lista_carros):
    codigo_remover = int(input('Digite o código do carro que deseja remover: '))
    indice = buscar_codigo(lista_carros, codigo_remover)
    if (indice != -1):
        lista_carros.pop(indice)
        print('Carro removido!')
    else:
        print('Carro não encontrado!')   

def exportarJson(lista_carros):
    fileName = input('Digite o nome do arquivo JSON: ') + ".json"
    if(len(lista_carros) > 0):
        with open(fileName, "w", encoding = "utf-8") as carFile:
            json.dump(lista_carros, carFile, ensure_ascii = False, indent = 4)
            print('Informações salvas no arquivo JSON!')
    else:
        print('Não existem carros registrados!')

def importarJson(lista_carros):
    fileName = input('Digite o nome do arquivo JSON: ') + ".json"
    lista_carros.clear()
    with open(fileName, "r", encoding = "utf-8") as carFile:
        binaryData = carFile.read()
        fileData = json.loads(binaryData)
        for carro in fileData:
            lista_carros.append(carro)
    print('Dados importados!')

if (__name__ == '__main__'):
    main()        