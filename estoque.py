#from arquivo import classe Cliente

from usuario import Usuario

class Estoque:
    def __init__(self, nome, codigo, quantidade, marca):
        self.nome = nome
        self.codigo = codigo
        self.quantidade = quantidade
        self.marca = marca

    def verEstoque(self):
        print(f"Produto: {self.nome}")
        print(f"Código: {self.codigo}")
        print(f"Quantidade: {self.quantidade}")
        print(f"Marca: {self.marca}")

    def verificarQuantidade(self):
        if self.quantidade <= 0:
            print("Estoque zerado.")
        elif self.quantidade <= 10:
            print("Atenção! Estoque muito baixo.")
        else:
            print(f"Quantidade em estoque: {self.quantidade}")

    def darEntrada(self, quantidade):
        if quantidade <= 0:
            print("Quantidade inválida para entrada.")
        else:
            self.quantidade += quantidade
            print(f"Entrada realizada. Nova quantidade: {self.quantidade}")

    def darSaida(self, quantidade):
        if quantidade <= 0:
            print("Quantidade inválida para saída.")
        elif quantidade > self.quantidade:
            print("Quantidade insuficiente em estoque.")
        else:
            self.quantidade -= quantidade
            print(f"Saída realizada. Nova quantidade: {self.quantidade}")

# Exemplo de uso
if __name__ == "__main__":
    # Criar produto no estoque
    produto1 = Estoque("Caneta", 1001, 50, "BIC")
    
    # Operações de estoque
    produto1.verEstoque()
    produto1.verificarQuantidade()
    produto1.darEntrada(10)
    produto1.darSaida(5)