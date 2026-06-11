from backend.database.database import cadastrar

def main():

    #solicitar dados
    nome= input("Digite seu nome: ")
    senha= input("Digite seu senha: ")
    cadastrar(nome,senha)



#chamar a funão main
if (__name__ == "__main__"):
    main()