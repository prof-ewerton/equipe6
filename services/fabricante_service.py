from database.fabricante_repository import FabricanteRepository
from entities.fabricante import Fabricante

class FabricanteService:
    TECNOLOGIAS_PERMITIDAS = ["ia", "nanotecnologia", "mecanica"]

    def __init__(self, repo: FabricanteRepository):
        self.repo = repo

    def criar(self, nome: str, quantidadeRobos: int, ativo: bool, tecnologia: str) -> str:
        if nome is None or nome.strip() == "":
            return "Nome obrigatório"

        if tecnologia not in self.TECNOLOGIAS_PERMITIDAS:
            return "Tecnologia inválida"

        fabricante = Fabricante(
            nome=nome.strip(),
            quantidadeRobos=quantidadeRobos,
            ativo=ativo,
            tecnologia=tecnologia
        )

        try:
            self.repo.criar(fabricante)
            return "Cadastro realizado com sucesso"
        except Exception:
            return "Erro na operação de cadastro"
        
    def list(self):
        return self.repo.find_all()
        
        


    def update(
        self,
        id: int = None,
        nome: str = "",
        quantidadeRobos: int = 0,
        ativo: bool = False,
        tecnologia: str = ""
        ) -> bool:
        
        fabricante = Fabricante(
            id = id,
            nome=nome,
            quantidadeRobos=quantidadeRobos,
            ativo=ativo,
            tecnologia=tecnologia,
            )
        return self.fabricante_repository.update(fabricante)