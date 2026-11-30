from entities.robo import Robo
from database.robo_repository import RoboRepository

class ServiceRobo:
    TECNOLOGIAS_PERMITIDAS = ["OpenIA", "Sonny2000", "LG360"]
    
    def __init__(self, repo: RoboRepository):
        self.repo = repo
    
    def criar(self, nome: str, anoFabricacao: int, ligado: bool, modelo: str) -> str:
        if nome is None or nome.strip() == "":
            return "Nome obrigatório"

        if modelo not in self.TECNOLOGIAS_PERMITIDAS:
            return "Modelo inválido"

        robo = Robo(
            nome=nome.strip(),
            anoFabricacao=anoFabricacao,
            ligado=ligado,
            modelo=modelo
        )

        try:
            self.repo.criar(robo)
            return "Cadastro realizado com sucesso"
        except Exception:
            return "Erro na operação de cadastro"

    
    def update(self, robo_id, nome, anoFabricacao, ligado, modelo) -> bool:
        try:
            self.repo.update(robo_id)
            return f"Atualização com id {robo_id} concluida"
        except Exception as e:
            return f"{e}"
        
    def sugestao(self):
        return self.repo.sugestao()