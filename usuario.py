
class Usuario:
    def __init__(self, nome_p, usuario_p, senha_p): 
        self.nome = nome_p
        self.usuario = usuario_p
        self.senha = senha_p

    def verDados(self, senha="admin123"):
        if senha == self.senha:
            print(f"Os dados: {self.nome} - {self.usuario} - {self.senha}")
        else:
            print("Senha incorreta. Acesso negado.")


Chico = Usuario("Francisco", "Chico", "admin123")
Chico.verDados("admin123")

Silvania = Usuario("Silvania", "Sil", "admin456")
Silvania.verDados("admin456")