def autenticacao(usuario, senha, usuarios):
    return usuarios.get(usuario) == senha

usuarios = {
    "admin": "1234",
    "joao": "senha123",
    "maria": "abc@2024"
}

usuario = input("Usuário: ")
senha = input("Senha: ")

if autenticacao(usuario, senha, usuarios):
    print("Autenticação bem-sucedida!")
else:
    print("Usuário ou senha incorretos.")