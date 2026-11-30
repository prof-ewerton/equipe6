class Fabricante:
    def __init__(self, nome: str = "", quantidadeRobos: int = 0, ativo: bool = False, tecnologia: str = "", id: int = None):
        self.id = id
        self.nome = nome
        self.quantidadeRobos = quantidadeRobos
        self.ativo = ativo
        self.tecnologia = tecnologia
    
