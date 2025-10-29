class Arqueiro:
    def __init__(self, nome, vida, força, precisão):
        self.nome=nome
        self.vida=vida
        self.força=força
        self.precisão=precisão
arqueiro=Arqueiro("legolas", 130, 75, 120)
print(arqueiro.precisão)