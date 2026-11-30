from entities.robo import Robo
from database.robo_repository import RoboRepository

class ServiceRobo:
    def __init__(self, repo: RoboRepository):
        self.repo = repo

    def create(self, nome: str, anoFabricacao: int, ligado: bool = False, modelo: str = "") -> int:
        nome, anoFabricacao = self._validar_robo(nome, anoFabricacao)
        
        if modelo not in ["OpenIA", "Sonny2000", "LG360"]:
            return "Categoria inválida"
        
        robo = Robo(nome, anoFabricacao, ligado, modelo)
        
        try:
            self.repo.criar(robo)
            return "Cadastro realizado com sucesso"
        except Exception:
            return "Erro na operação de cadastro"
    
    def _validar_robo(self, nome: str, anoFabricacao: int):
        nome = nome.strip()
        
        if not nome:
            return ValueError("O nome do robô é obrigatório.")
        if type(anoFabricacao) is not int:
            return ValueError("O ano de fabricação do robô deve ser um número inteiro.")
        
        return nome, anoFabricacao
    
    def update(
        self,
        nome: str,
        anoFabricacao: int,
        robo_id: int | None = None,
        ligado: bool = False,
        modelo: str = ""
        ) -> bool:
        
        robo = Robo(
            robo_id=robo_id,
            nome=nome,
            anoFabricacao=anoFabricacao,
            ligado=ligado,
            modelo=modelo,
            )
        return self.repo.update(robo)
    