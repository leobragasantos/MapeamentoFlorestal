# ============================================================
# MAPEADOR FLORESTAL
# Trabalho de avaliação do módulo de Python
# Autor: Leonardo Braga dos Santos (Léo Braga)
#
# O programa guarda proprietários florestais e as suas
# propriedades num ficheiro JSON. Permite criar, remover,
# mudar o estado (Limpa / Não Limpa) e fazer consultas.
# ============================================================

# Exemplo do caminho do ficheiro de dados:
#C:/Users/LeoBraga/Desktop/IEFP_TEC_ESP_PROG_SI/RUI_BOTICAS/listaProprietarios.json

import json  # ler e gravar o ficheiro .json
from datetime import date, datetime  # usar a data do sistema
import os  # comandos do sistema operativo

# Limpa o ecrã: imprime 50 linhas em branco
def limparTela():

    for _ in range(50):
        print ()#os.system("cls" if os.name == "nt" else "clear")



# Desenha o menu principal
def menu():

    print (f"\n===================================================================================================================")
    print ("=                                           MAPEADOR FLORESTAL - MENU                                             =")
    print ("=                                                                                                                 =")
    print ("=  [1] = Criar Proprietário         |     [3] = Adicionar Propriedade      |     [5] = Alterar Limpa / Não Limpa  =")
    print ("=                                   |                                      |                                      =")
    print ("=  [2] = Remover Proprietário       |     [4] = Remover Propriedade        |     [6] = Consultas                  =")
    print ("=                                                                                                                 =")
    print ("=  SAIR [0]                                                                                    versão 03.03.2026  =")
    print ("===================================================================================================================")



# Desenha o menu das consultas
def menuImpressao():

    print (f"\n===================================================================================================================")
    print ("=                                     MAPEADOR FLORESTAL - CONSULTAS                                              =")
    print ("=                                                                                                                 =")
    print ("=                     (  Por Proprietários  )                                         (  Por Área  )              =")
    print ("=                                                                    |                                            =")
    print ("=  [1] = Lista Completa                 [3] = Área Total             |       [5] = Limpa / Não Limpa              =")
    print ("=                                                                    |                                            =")
    print ("=  [2] = Nomes                          [4] = Limpa / Não Limpa      |       [6] = '>' para '<' - (Não Limpas)    =")
    print ("=                                                                    |                                            =")
    print ("=  RETORNAR AO MENU ANTERIOR [0]                                                              versão 2.12.3.1416  =")
    print ("===================================================================================================================")



# Lê o ficheiro JSON e devolve a lista de proprietários
def abrirArquivoProprietarios(caminhoProprietarios):

    try:
        with open(caminhoProprietarios, "r", encoding="utf-8") as ficheiro:
            return json.load(ficheiro)
    # Se o ficheiro não existir, começa com uma lista vazia
    except FileNotFoundError:
        return []



# Grava a lista de proprietários no ficheiro JSON
def salvarArquivoproprietarios(caminhoProprietarios, listaProprietarios):

    with open(caminhoProprietarios, "w", encoding="utf-8") as ficheiro:
        # indent=4 deixa o ficheiro legível, ensure_ascii=False mantém os acentos
        json.dump(listaProprietarios, ficheiro, indent=4, ensure_ascii=False)



# OPÇÃO 1: cria um novo proprietário
def adicionarProprietario(listaProprietarios):

    for proprietario in listaProprietarios:
        # Mostra quem já está na lista
        print (f"ID: {proprietario["id"]} - Nome: {proprietario["nome"]} - Contacto: {proprietario["contacto"]}")

    print (f"\nNOVO(A) PROPRIETÁRIO(A):\n")

    try:
        nome = str(input("                Nome: "))
        # O contacto serve de identificação, não pode repetir
        contacto = int(input("            Contacto: "))
    
        contactoExiste = False

        for proprietario in listaProprietarios:
            if proprietario["contacto"] == contacto:
                contactoExiste = True


        # Só cria se o contacto ainda não existir
        if contactoExiste == False:

            # O ID novo é o maior ID da lista + 1
            maiorId = 0
            for proprietario in listaProprietarios:
                if proprietario["id"] > maiorId:
                    maiorId = proprietario["id"]
                    
            id = maiorId + 1
            
            listaPropriedades = []

            # Cada proprietário é um dicionário, com a lista de propriedades vazia
            proprietario = {"id": id, "nome": nome, "contacto": contacto, "propriedades": listaPropriedades}

            listaProprietarios.append(proprietario)

            print (f"\n\nProprietário adicionado com sucesso.\n")

        else:
            limparTela()
            print (f"\n\nContacto já existe para o nome {proprietario["nome"]}. Próximo passo seria adicionar nova propriedade.\n\n Obrigado!!!\n")
    
    except ValueError:
        # O try/except evita que o programa rebente se escreverem letras
        print ("Por favor só números !!!")
    except UnboundLocalError:
        print ("Continue a tentar!!!")



# OPÇÃO 3: junta uma propriedade a um proprietário que já existe
def adicionarPropriedade(listaProprietarios):

    for proprietario in listaProprietarios:
        print (f"\n---------------------------------------------------------")
        print (f"ID: {proprietario["id"]} | Nome: {proprietario["nome"]} - Contacto: {proprietario["contacto"]}")
        for propriedade in proprietario["propriedades"]:
            print (f"                        Código: {propriedade[0]} - Estado: {propriedade[4]}")

    try:
        # Procura o proprietário pelo contacto
        contacto = int(input(f"\nDigite o contacto do proprietário: "))
    
        contactoExiste = False
        guardarProprietario = None

        for proprietario in listaProprietarios:
            if proprietario["contacto"] == contacto:
                guardarProprietario = proprietario
                contactoExiste = True

        if contactoExiste != False:
                
            # Fica no ciclo enquanto o utilizador quiser adicionar mais
            novaPropriedade = 1

            while novaPropriedade == 1:

                listaPropriedades = guardarProprietario["propriedades"]

                # O código da nova propriedade é o maior que existe + 1
                maiorCodigo = 0
                for proprietario in listaProprietarios:
                    for propriedade in proprietario["propriedades"]:
                        if propriedade[0] > maiorCodigo:
                            maiorCodigo = propriedade[0]

                codigo = maiorCodigo + 1
                print (f"Esta propriedade está a ser adicionada ao Sr.(a) {guardarProprietario["nome"]}")

            
                area = int(input(f"Área(m2): "))
                coord_x = float(input(f"Coordenada X: "))
                coord_y = float(input(f"Coordenada Y: "))
                vegetacao = str(input(f"Tipo de vegetação: "))
            
                verficaEstado = int(input(f"Estado (0 - Limpa ou 1 - Não Limpa) Digite 0 ou 1: "))

                # 0 = Limpa  |  1 = Não Limpa
                estado = "Limpa" if verficaEstado == 0 else "Não Limpa"

                #Data preenchida automaticamente com o a data do sistema que está executando;
                diaSistema = datetime.now()
                dataLimpeza = diaSistema.strftime("%d/%m/%Y")

                # Cada propriedade é um tuplo: código, área, coordenadas, vegetação, estado e data
                propriedade = (codigo, area, (coord_x,coord_y), vegetacao, estado, dataLimpeza)

                listaPropriedades.append(propriedade)

                #limparTela()
                    
                print(f"\nPropriedade adicionada com sucesso.\n")

                novaPropriedade = int(input(f"Nova Propriedade - 1 | Para Retornar - 0 : "))

        else:
            
            print(f"\nContacto não foi encontrado.")

    except ValueError:
        print (f"Somente números!!!")
    except UnboundLocalError:
        print (f"Tente outra vez!!!")


# OPÇÃO 2: apaga um proprietário e todas as propriedades dele
def apagarProprietario(listaProprietarios):

    limparTela()

    print(f"\n###### ATENÇÃO ######\n\n\n")
    print("TODAS PROPRIEDADES DO PROPRIETÁRIO SERÃO REMOVIDAS JUNTAS COM O PROPRIETÁRIO\n\n\n")
    
    try:
        # Pede confirmação antes de apagar
        verificarOpcao = str(input(f"DESEJA CONTINUAR (S-sim ou N-não): ")).lower()
        
        confirmarOpcao = True if verificarOpcao == "s" else False
        
        while confirmarOpcao == True:

            for proprietario in listaProprietarios:
                    print(f"\n---------------------------------------------------------")
                    print(f"ID: {proprietario["id"]} | Nome: [   {proprietario["nome"]}   ]")
                    for propriedade in proprietario["propriedades"]:
                        print(f"                        Código: {propriedade[0]} - Estado: {propriedade[4]}")


            # Contacto do proprietário a remover
            removerProprietario = int(input(f"\nDigite o CONTACTO do Proprietário: "))


            removerConfirmarOk = True

            while removerConfirmarOk == True:

                proprietarioSelecionado = None

                for proprietario in listaProprietarios:
                    if proprietario["contacto"] == removerProprietario:
                        proprietarioSelecionado = proprietario

                if proprietarioSelecionado is not None:
                    print(f"\nO PROPRIETÁRIO E TODAS AS PROPRIEDADES DO(A):\n\nSr.(a): {proprietarioSelecionado["nome"]}")
                    print(f"\nSERÃO REMOVIDAS!!!")

                verificaOpcao = str(input(f"\nDESEJA CONTINUAR? (S - Sim ou N- Não): ")).lower()

                confirmarOpcao = True if verificaOpcao == "s" else False

                while confirmarOpcao == True:

                    for proprietario in listaProprietarios:
                        if proprietario["contacto"] == removerProprietario:
                            # Tira o proprietário da lista
                            listaProprietarios.remove(proprietarioSelecionado)
                            print(f"\n\nProprietário {proprietarioSelecionado["nome"]} removido com sucesso.\n\n")

                    confirmarOpcao = False

                removerConfirmarOk = False

            confirmarOpcao = False

    except ValueError:
        print (f"Somente números!!!")
    except UnboundLocalError:
        print (f"Tente outra vez!!!")


# OPÇÃO 4: apaga só uma propriedade
def apagarPropriedade(listaProprietarios):

    limparTela()

    print("###### ATENÇÃO ######")
    print(" ")
    print(" ")
    print(" ")
    print("UMA PROPRIEDADE SERÁ REMOVIDAS")
    print(" ")
    print(" ")
    print(" ")
    
    try:
        verificarOpcao = str(input(f"DESEJA CONTINUAR? (S-sim ou N-não): ")).lower()
        
        confirmarOpcao = True if verificarOpcao == "s" else False
        
        while confirmarOpcao == True:

            for proprietario in listaProprietarios:
                print(f"\n=================================================================================================")
                print(f"ID: {proprietario["id"]} - Nome: {proprietario["nome"]} - Contacto: [   {proprietario["contacto"]}   ]\n")
                for propriedade in proprietario["propriedades"]:
                    print(f"Código: {propriedade[0]} -- Área: {propriedade[1]} | Vegetação: {propriedade[3]} | Estado: {propriedade[4]} | Data Última Limpeza: {propriedade[5]}")
                    print(f"-   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -   -")
            
            # Primeiro escolhe-se o proprietário...
            imprimirPropriedade = int(input(f"\nDigite o CONTACTO do proprietário da propriedade a ser removida: "))

            limparTela()

            for proprietario in listaProprietarios:
                if proprietario["contacto"] == imprimirPropriedade:
                    print(f"\n================================================================")
                    print(f"ID: {proprietario["id"]} - Nome: {proprietario["nome"]} - Contacto: [   {proprietario["contacto"]}   ]\n")
                    for propriedade in proprietario["propriedades"]:
                        print(f"Código: [   {propriedade[0]}   ] -- Área: {propriedade[1]} | Vegetação: {propriedade[3]} | Estado: {propriedade[4]} | Data Última Limpeza: {propriedade[5]}\n")
                    print(f"================================================================")


            # ...e depois o código da propriedade
            removerPropriedade = int(input(f"Por favor digite o CÓDIGO da propriedade a ser REMOVIDA: "))

            removerConfirmarOk = True

            while removerConfirmarOk == True:
                
                for proprietario in listaProprietarios:
                    if proprietario["contacto"] == imprimirPropriedade:
                        for propriedade in proprietario["propriedades"]:
                            if propriedade[0] == removerPropriedade:
                                print(f"\nA PROPRIEDADE:\n\n         Código: {removerPropriedade}")
                                print(f"         Proprietário(a) Sr.(a): {proprietario["nome"]}")
                                print(f"\nSERÁ REMOVIDO!!!")

                verificaOpcao = str(input(f"\nCONFIRMA? (S - Sim ou N- Não): ")).lower()

                confirmarOpcao = True if verificaOpcao == "s" else False

                while confirmarOpcao == True:

                    for proprietario in listaProprietarios:
                        if proprietario["contacto"] == imprimirPropriedade:
                            for propriedade in proprietario["propriedades"]:
                                if propriedade[0] == removerPropriedade:
                                    # Tira a propriedade da lista do proprietário
                                    proprietario["propriedades"].remove(propriedade)
                    print(f"\nPropriedade código: [ {removerPropriedade} ] removido com sucesso.\n\n")


                    confirmarOpcao = False

                removerConfirmarOk = False

            confirmarOpcao = False
    except ValueError:
        print (f"Somente números!!!")
    except UnboundLocalError:
        print (f"Tente outra vez!!!")


# OPÇÃO 5: muda o estado da propriedade (Limpa / Não Limpa)
def alterarEstadoPropriedade(listaProprietarios):

    for proprietario in listaProprietarios:
        print(f"\n---------------------------------------------------------------------------------------------")
        print(f"ID: [ {proprietario["id"]} ] | Nome: {proprietario["nome"]} - Contacto: [   {proprietario["contacto"]}   ]")
        for propriedade in proprietario["propriedades"]:
            print(f"                        Código: {propriedade[0]} - Estado: {propriedade[4]} - Data Última Limpeza: {propriedade[5]}")

    try:
        proprietarioAlterar = int(input(f"\n\n\n\nQual o CONTACTO do proprietário que deseja alterar o estado da propriedade - [ CONTACTO ]: "))

        for proprietario in listaProprietarios:
            if proprietario["contacto"] == proprietarioAlterar:
                print(f"\n================================================================================================")
                print(f"ID: {proprietario["id"]} | Nome: {proprietario["nome"]}\n")
                for propriedade in proprietario["propriedades"]:
                    print(f"Código: [  {propriedade[0]}  ] -- Área: {propriedade[1]} | Vegetação: {propriedade[3]} | Estado: [   {propriedade[4]}   ] | Data Última Limpeza: {propriedade[5]}")
                print(f"================================================================================================")


                codigoPropriedade = int(input(f"\nQual o código da propriedade [ CÓDIGO ]: "))
                # Pede o novo estado
                novoEstado = int(input(f"\nQual a NOVA situação da propriedade ( [0] - Limpa  ou  [1] - Não Limpa): "))

                estado = "Limpa" if novoEstado == 0 else "Não Limpa"

                diaSistema = datetime.now()
                novaDataLimpeza = diaSistema.strftime("%d/%m/%Y")

                mostrarPropriedadeAlterada = None

                # Percorre com índice (i) para substituir na posição certa
                for i in range(len(proprietario["propriedades"])):
                    propriedade = proprietario["propriedades"][i]

                    if propriedade[0] == codigoPropriedade:

                        # Um tuplo não se pode alterar: cria-se um novo com o estado e a data novos
                        propriedadeAlterada = (propriedade[0], propriedade[1], propriedade[2], propriedade[3], estado, novaDataLimpeza)

                        proprietario["propriedades"][i] = propriedadeAlterada
                        mostrarPropriedadeAlterada = propriedadeAlterada

                print (f"\n\n\n================================================================================================")
                print (f"ID: {proprietario["id"]} | Nome: {proprietario["nome"]}\n")
                if mostrarPropriedadeAlterada != None:
                    print (f"Código: {mostrarPropriedadeAlterada[0]} -- Área: {mostrarPropriedadeAlterada[1]} | Vegetação: {mostrarPropriedadeAlterada[3]} | Estado: [   {mostrarPropriedadeAlterada[4]}   ] | Data Última Limpeza: {mostrarPropriedadeAlterada[5]}")
                print (f"================================================================================================")

                print (f"                                Estado alterado com sucesso!!!\n\n\n")
                

    except ValueError:
        print (f"Somente números!!!")
    except UnboundLocalError:
        print (f"Tente outra vez!!!")



# FUNÇÃO PRINCIPAL: liga tudo e controla os menus
def main():

    #C:/Users/LeoBraga/Desktop/IEFP_TEC_ESP_PROG_SI/RUI_BOTICAS/listaProprietarios.json

    limparTela()

    # Pede o caminho do ficheiro e carrega os dados para memória
    caminho = input(f"\n\nPor favor digite o caminho completo do ficheiro juntamente com o nome do ficheiro: ")
    listaProprietarios = abrirArquivoProprietarios(caminho)

    limparTela()

    menu()

    try:
                                    
        opcao = int(input(f"\nEscolha uma das opções: "))
    
        # Repete o menu até o utilizador escrever 0
        while opcao != 0:
    
            # match / case: corre a opção que foi escolhida
            match opcao:
    
                #######################################
                ########## ADICIONAR PROPRIETÁRIO #####
                #######################################
                case 1:

                    # Faz a alteração e grava logo no ficheiro
                    adicionarProprietario(listaProprietarios)
                    salvarArquivoproprietarios(caminho, listaProprietarios)


                #######################################
                ########## REMOVER PROPRIETÁRIO #######
                #######################################
                case 2:

                    apagarProprietario(listaProprietarios)
                    salvarArquivoproprietarios(caminho, listaProprietarios)


                #######################################
                ########## ADICIONAR PROPRIEDADE ######
                #######################################
                case 3:

                    adicionarPropriedade(listaProprietarios)
                    salvarArquivoproprietarios(caminho, listaProprietarios)
                

                ########################################
                #REMOVER PROPRIEDADE ###################
                ########################################
                case 4:

                    apagarPropriedade(listaProprietarios)
                    salvarArquivoproprietarios(caminho, listaProprietarios)   
            

                ########################################
                ### ALTERAR LIMPA / NÃO LIMPA ##########
                ########################################
                case 5: 

                    alterarEstadoPropriedade(listaProprietarios)
                    salvarArquivoproprietarios(caminho, listaProprietarios) 


                ########################################
                ### CONSULTAS DIVERSAS #################
                ########################################
                case 6:

                    limparTela()

                    menuImpressao()

                    opcao = int(input(f"\nEscolha uma das opções: "))
    
                    while opcao != 0:

                
                        match opcao:
                        
                            ###### IMPRESSÃO COMPLETA
                            case 1:

                                limparTela()

                                for proprietario in listaProprietarios:

                                    print(f"\n\n»»  PROPRIETÁRIO  »»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»")
                                    print(f"ID: {proprietario["id"]} - Nome: {proprietario["nome"]}")
                                    print(f"Contacto:", proprietario["contacto"])

                                    for propriedade in proprietario["propriedades"]:

                                        print(f"                    -------------------------------------------------")
                                        print(f"                    Código: [  {propriedade[0]}  ]")
                                        print(f"                    Área: {propriedade[1]} m²")
                                        print(f"                    Coordenadas x e y: {propriedade[2][0]}, {propriedade[2][1]}")
                                        print(f"                    Vegetação: {propriedade[3]} - Estado: [ {propriedade[4]} ]")
                                        print(f"                    Data Limpeza: {propriedade[5]}")

                                    print(f"»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»»")



                            ###### IMPRESSÃO SÓ DOS NOMES DOS PROPRIETÁRIOS
                            case 2:
                    
                                print("\nPROPRIETÁRIOS: \n")
                                for proprietario in listaProprietarios:
                                    print (f"{proprietario["id"]} - Sr.(a) {proprietario["nome"]}")



                            ### VER Á ÁREA TOTAL QUE CADA PROPRIETÁRIO POSSUI
                            case 3:

                                print(f"\nÁREA TOTAL POR PROPRIETÁRIO -----------------------------------")
                                print(f"_______________________________________________________________")
                                for proprietario in listaProprietarios:
                                    # Soma as áreas de todas as propriedades deste proprietário
                                    somaArea = 0
                                    print(f"***************************************************************")
                                    for propriedade in proprietario["propriedades"]:
                                        somaArea += propriedade[1]
                                        
                                    print(f"Sr.(a) {proprietario["nome"]}\n                       - Área total: [  {somaArea}  ] m²")
                                    print(f"_______________________________________________________________")

                            
                            
                            ### VER A ÁREA TOTAL QUE CADA PROPRIETÁRIO TEM LIMPA OU POR LIMPAR
                            case 4:    

                                print(f"\nÁREA TOTAL DE LIMPA E NÃO LIMPA POR PROPRIETÁRIO ------------")
                                print(f"_____________________________________________________________")

                                #loop para verificar todos os proprietários
                                for proprietario in listaProprietarios:
                                    totalLimpo = 0
                                    totalNaoLimpo = 0
                                    print(f"*************************************************************")
                                    
                                    #loop para verificar todas as propriedades e fazer a contagem de áreas limpas e não limpas
                                    for propriedade in proprietario["propriedades"]:
                                        if propriedade[4] == "Limpa":
                                            totalLimpo += propriedade[1]
                                        elif propriedade[4] == "Não Limpa":
                                            totalNaoLimpo += propriedade[1]
                                    print(f"Sr.(a) {proprietario["nome"]}\n                            Área Total Limpa: [  {totalLimpo}  ] m²")
                                    print(f"                        -           -           -           -")
                                    print(f"                        Área Total Não Limpa: [  {totalNaoLimpo}  ] m²")
                                    print(f"_____________________________________________________________")

                                
                            
                            ### VER A ÁREA TOTAL MAPEADA LIMPA E POR LIMPAR
                            case 5:

                                
                                print(f"\nÁREA TOTAL MAPEADA -----------------------------------------")
                                print(f"_____________________________________________________________")
                                totalLimpo = 0
                                totalNaoLimpo = 0
                                
                                for proprietario in listaProprietarios:
                                    for propriedade in proprietario["propriedades"]:
                                        if propriedade[4] == "Limpa":
                                            totalLimpo += propriedade[1]
                                        elif propriedade[4] == "Não Limpa":
                                            totalNaoLimpo += propriedade[1]
                                print(f"\n                          Área Total Mapeada: [  {totalLimpo + totalNaoLimpo}  ] m²")           
                                print(f"                        -           -           -           -")
                                print(f"                            Área Total Limpa: [  {totalLimpo}  ] m²")
                                print(f"                        -           -           -           -")
                                print(f"                        Área Total Não Limpa: [  {totalNaoLimpo}  ] m²")
                                print(f"_____________________________________________________________")



                            ### OBTER LISTA POR PROPRIETÁRIO COM PROPRIEDADE NÃO LIMPA
                            ### ORDENAÇÃO DECRESCENTE POR ÁREA
                            case 6:

                                print(f"\nCÓDIGOS DAS ÁREAS [ NÃO LIMPAS ] POR PROPRIETÁRIOS -----------------------------------")
                                print(f"**************************************************************************************")
                                print(f"ORDENAÇÃO DECRESCENTE POR ÁREA:                               ")

                                totalNaoLimpa = 0
                                listaNaoLimpa = []

                                #CONTAR TOTAL DE ÁREA NÃO LIMPA
                                for proprietario in listaProprietarios:
                                    for propriedade in proprietario["propriedades"]:
                                        if propriedade[4] == "Não Limpa":
                                            listaNaoLimpa.append((proprietario, propriedade))
                                            totalNaoLimpa += 1

                                # ORDENAR EM ORDEM DECRESCENTE POR ÁREA DE ÁREA POR LIMPAR
                                # BUBBLE SORT: compara pares e vai trocando até ficar ordenado
                                for i in range(len(listaNaoLimpa)):
                                    for j in range(len(listaNaoLimpa) - 1):

                                        propriedadeAtual = listaNaoLimpa[j][1]
                                        proximaPropriedade = listaNaoLimpa[j + 1][1]

                                        areaAtual = propriedadeAtual[1]
                                        proximaArea = proximaPropriedade[1]

                                        # ORDENAR POR ORDEM DECRESCENTE
                                        if areaAtual < proximaArea:
                                            # Variavel temporaria para trocar os dois elementos de lugar
                                            areaTemporaria = listaNaoLimpa[j]
                                            listaNaoLimpa[j] = listaNaoLimpa[j + 1]
                                            listaNaoLimpa[j + 1] = areaTemporaria

                                # IMPRIMIR A LISTA NÃO LIMPA 
                                for codigo in listaNaoLimpa:
                                    proprietario = codigo[0]
                                    propriedade = codigo[1]

                                    print(f"\nNome: {proprietario["nome"]} - Contacto: {proprietario["contacto"]}     cód.: [   {propriedade[0]}   ]     área: [   {propriedade[1]}   ] m²")

                                print (f"\n-             -             -             -             -             -             -")
                                print (f"                   Total de Propriedades Não Limpas: [ {totalNaoLimpa} ]")
                                print (f"_____________________________________________________________________________________")

                        menuImpressao()

                        opcao = int(input(f"\nDigite nova opção: "))

            #limparTela()

            menu()

            opcao = int(input(f"\nDigite nova opção: "))

    except ValueError:
        print (f"Somente números!!!")
    except UnboundLocalError:
        print (f"Tente outra vez!!!")    


    # Antes de terminar, grava tudo outra vez
    salvarArquivoproprietarios(caminho, listaProprietarios)

    print(f"\n\nConteúdo gravado com sucesso no ficheiro.")
    print ("___________________________________________________________")
    print (f"\nThanks for your time - Mapeador Florestal")
    print (f"                                            - by Léo Braga.\n\n\n")

 
# Só corre a função main se este ficheiro for executado diretamente
if __name__ == "__main__":
    main()