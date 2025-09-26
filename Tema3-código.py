def obter_sobrenome():
    #Função mais profunda na pilha
    #Apenas retorna o sobrenome
    return " Lima"

def montar_nome_completo():
    #Essa função chama a anterior para pegar o sobrenome
    sobrenome = obter_sobrenome()
    #Usa o resultado para montar o nome completo
    return "Victor" + sobrenome

def iniciar():
    #Função principal que inicia o processo
    nome_final = montar_nome_completo()
    #Mostra o resultado final
    print(f"Nome gerado: {nome_final}")

#Início do Programa
iniciar()