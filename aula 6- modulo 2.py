import os
def adicionar_dados():
    nome_doficheiro = input("nome do ficheiro:")


    if nome_doficheiro=="agentes.txt":
        nome=input("nome do agente:")
        idade=input("idade do agente:")
        conteudo= nome+"\n"+idade+"\n"
    else:
        conteudo= input(" Escreve aqui oque queres adicionar")
        conteudo+="\n"
    with open(nome_doficheiro,"a") as f:
        f.write(conteudo)
def pesquisar_dados():
    ficheiro=input("Qual o nome do ficheiro que voce quer pesquisar dentro:")
    agentes=False
    linhadoconteudo=0
    palavra=input("Palavra a procurar:")
    if not os.path.exists(ficheiro):
        return
    with open(ficheiro,"r") as f:
        if ficheiro == "agentes.txt":
            agentes=True

        for num_linha, conteudo in enumerate(f,1):
            if palavra.lower() in conteudo.lower():
                linhadoconteudo=num_linha
        entrada=True
        if agentes==True:
            for num_linha, conteudo in enumerate(f,1):
                if(num_linha==linhadoconteudo and entrada==True):
                    nome= conteudo.rstrip(2)
                    linhadoconteudo+=1
                    entrada=False
                if(num_linha==linhadoconteudo):
                    idade=conteudo.rstrip(2)
                    print(f"{nome},{idade}")
        else:
            print(f"essa palavra, encontra-se na linha {linhadoconteudo}")

#def menu():
    #escolha=int(input("escolha"))
    #if escolha==1:
      #  adicionar_dados()
     #   menu()
   # if escolha==2:
     #   pesquisar_dados()
     #   menu()
