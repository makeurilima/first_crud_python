import sqlite3

conn = sqlite3.connect('database_usuarios.db')
cursor = conn.cursor()


def criar_tabela():
    cursor.execute("""
 CREATE TABLE IF NOT EXISTS usuarios (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 nome TEXT NOT NULL,
 email TEXT NOT NULL UNIQUE
 );
 """)


def inserir_usuario(nome, email):
    try:
        cursor.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
        conn.commit()
        print(f"Usuário '{nome}' inserido com sucesso.")
    except sqlite3.IntegrityError:
        print(f"Erro: O email '{email}' já existe.")


def ler_usuarios():
    cursor.execute("SELECT * FROM usuarios")
    return cursor.fetchall()


def atualizar_nome_usuario(id, novo_nome):
    cursor.execute("UPDATE usuarios SET nome = ? WHERE id = ?", (novo_nome, id))
    conn.commit()
    print(f"Nome do usuário com ID {id} atualizado para '{novo_nome}'.")


def deletar_usuario(id):
    cursor.execute("DELETE FROM usuarios WHERE id = ?", (id,))
    conn.commit()
    print(f"Usuário com ID {id} deletado com sucesso.")


criar_tabela()

# CREATE: Inserir novos usuários
print("\n--- INSERINDO USUÁRIOS ---")
inserir_usuario("Vitório", "vitorio@email.com")
inserir_usuario("Keila", "keila@email.com")
inserir_usuario("Ana", "ana@email.com")

# READ: Ler e mostrar todos os usuários
print("\n--- LISTA DE USUÁRIOS ATUAL ---")
usuarios = ler_usuarios()
for usuario in usuarios:
    print(usuario)

# UPDATE: Atualizar o nome de um usuário
print("\n--- ATUALIZANDO UM USUÁRIO ---")
atualizar_nome_usuario(3, "Ana Silva")

# READ: Ler novamente para ver a atualização
print("\n--- LISTA APÓS ATUALIZAÇÃO ---")
usuarios = ler_usuarios()
for usuario in usuarios:
    print(usuario)

# DELETE: Deletar um usuário
print("\n--- DELETANDO UM USUÁRIO ---")
deletar_usuario(2)

# READ: Ler pela última vez para ver a remoção
print("\n--- LISTA FINAL ---")
usuarios = ler_usuarios()
for usuario in usuarios:
    print(usuario)

# 5. Fechar a conexão
onn.close()
