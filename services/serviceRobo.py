from entities.robo import Robo
from database.robo_repository import RoboRepository

class ServiceRobo:
    def __init__(self, repo: RoboRepository):
        self.repo = repo
    
    def criar(self, nome, anoFabricaco, ligado, modelo) -> str:
        if nome.strip() == "" or nome is None:
            return "Nome obrigatório"
        
        if modelo not in ["OpenIA", "Sonny2000", "LG360"]:
            return "Modelo inválido"
        
        if type(anoFabricacao) is not int:
            return ValueError("O ano de fabricação do robô deve ser um número inteiro.")
        
        robo = Robo(nome, anoFabricacao, ligado, modelo)
        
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
    