#importar uma biblioteca
import sqlite3

#função principal
# c# -void
# javascript - function

def cadastrar(nome,senha):
    conexao= sqlite3.connect("./banco.db")
    cursor= conexao.cursor()

    #criando tabela
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS usuarios(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nome TEXT NOT NULL,
                   senha TEXT NOT NULL)
                   
                   """)
    
    cursor.execute("""
        INSERT INTO usuarios(nome, senha)
        VALUES (?, ?)
    """, (nome, senha))

    conexao.commit()
    conexao.close()


def main():

    cadastrar("teste","123")
    

#chama a função
if(__name__=="__main__"):
    main()