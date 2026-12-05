def organizar_matriz(matriz, b):

    #CHECANDO SE A MATRIZ É QUADRATICA
    n = len(matriz) #conta quantidade de linhas
    n_colunas = len(matriz[0]) #conta quantidade de colunas
    if n != n_colunas: #se linhas e colunas tiverem quantidade diferentes exibe erro
        raise ValueError("\n Matriz não é quadrática \n")

    #CHECA SE A DIAGONAL É NÃO NULA E FAZ INVERSÕES NECESSÁRIAS
    for i in range(n): 
        if matriz[i][i] == 0:
            print(f"\n foi necessário fazer inversão da matriz para evitar diagonal nula\n")
            for j in range(i+1, n):
                if matriz[j][i] != 0:
                    matriz[i], matriz[j] = matriz[j], matriz[i]
                    b[i], b[j] = b[j], b[i]
                    break
            else:
                raise ValueError("Não foi possivel obter diagonal não nula")
    
    return matriz, b, n

def gauss_sidel(matriz, b, tolerancia):

    #PASSO 3:
    n = len(matriz) #lê a quantidade de linhas da matriz A
    listaX = [0.0] * n  #começando com valores em 0 para todo X, com a mesma quantidade de linhas da matriz A
    parar = False   #condição de parada inicia em falso
    erro = [100.0] * n  #erro inicia em 100%

    ##  impressão do cabeçalho  ###########
    cabecalho = f"{'I':^5} | "
    for i in range(n):
        cabecalho += f"{'x' + str(i + 1):^12} | "
    for i in range(n):
        cabecalho += f"{'ErroX' + str(i + 1):^12} | "
    print(cabecalho)
    #######################################

    # PASSO 4:
    #######################################
    ##   INICIO DO LOOPING DO METODO AQUI
    #######################################
    iteracao = 1 # inicia a primeira iteração
    while not parar: #repete enquanto parar não for verdadeiro
        
        listaX_antiga = listaX[:]   #serve para salvar a lista atual antes de gerar novos valores para todos os X

        ##  Trecho responsável em fazer o cáculo do método  #####
        for i in range(n):  #percorre as linhas da matriz
            soma = 0
            for j in range(n):  #percorre as posições da linha
                if i != j:  #condição para ignorar posições da diagonal na soma
                    soma = soma + matriz[i][j]*listaX[j]
            listaX[i] = (b[i] - soma)/matriz[i][i]
        ########################################################

        #PASSO 5:
        ## Calcula o erro relativo a partir da 2 iteração ##
        if iteracao != 1:
            for i in range(n):
                erro[i] = abs(((listaX[i] - listaX_antiga[i])/listaX[i])*100)
        ####################################################

        ## Apenas impressão dos resultados no terminal #########
        resultado = f"{iteracao:^5} | "
        for i in range(n):
            resultado += f"{listaX[i]:^12.8f} | "
        for i in range(n):
            resultado += f"{erro[i]:^12.8f} | "
        print(resultado)
        ########################################################

        #PASSO 6:
        ## Condição de parada ##################################
        """
        Percorre cada X, para cada X que corresponde a tolerancia adiciona +1 na soma.
        Quando a soma corresponde ao total de linhas da matriz, a condição foi satisfeita e retorna True parar parar
        Caso não, adicona +1 na iteração e parte para a proxima iteração
        """
        condicao_parar = 0
        for i in range(n):
            if erro[i] <= tolerancia:
                condicao_parar += 1
        if condicao_parar == n:
            parar = True
        else:
            iteracao += 1
        ########################################################

    return iteracao, listaX

if __name__ == "__main__":
    
    TOLERANCIA = 3.0 #porcentagem de tolerancia de erro
    
    #MATRIZ A
    A = [
        [10, 2, 1, 1],
        [1, 12, 2, 1],
        [2, 1, 10, 2],
        [1, 2, 1, 10],]
    
    B = [14.0, 18.0, 15.0, 14.0] #MATRIZ B
    
    """ Exemplo de matriz com valor nulo na diagonal
    A = [
        [0, 2, 1, 1],
        [10, 1, 2, 1],
        [2, 1, 10, 2],
        [1, 2, 1, 10]]
    
    B = [14, 18, 15, 14]
    """
    """ Exemplo de matriz não quadrática
    A = [
        [10, 2, 1],
        [1, 12, 2],
        [2, 1, 10],
        [1, 2, 1],]
        
    B = [14.0, 18.0, 15.0] #MATRIZ B
    """

    try:
        #PASSO 1: ORGANIZAR A MATRIZ PARA QUE A DIAGONAL SEJA NÃO NULA
        matriz, b, ordem = organizar_matriz(A, B)

        #PASSO 2: EXECUTAR O METODO
        i, lista_solucao = gauss_sidel(matriz, b, TOLERANCIA)
        print(f"\n Iterações totais: {i}")
        print("\n Solução: ")
        for i in range(ordem):
            print(f"{'X'+str(i+1)}: {lista_solucao[i]}")

    except ValueError as erro:
        print(f"erro {erro}")




