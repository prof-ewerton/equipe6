from database.missao_repository import MissaoRepository
from entities.missao import Missao

class MissaoService:
    def __init__(self, repo: MissaoRepository):
        self.repo = repo
        
    def criar(self, nome, duracao, concluida, categoria) -> str:
        if nome.strip() == "" or nome is None:
            return "Nome obrigatório"
        
        if categoria not in ["combate", "exploracao", "resgate"]:
            return "Categoria inválida"
        
        missao = Missao(nome, duracao, concluida, categoria)
        
        try:
            self.repo.criar(missao)
            return "Cadastro realizado com sucesso"
        except Exception:
            return "Erro na operação de cadastro"
        
    def update(
        self,
        missao_id: int | None = None,
        nome: str = "",
        duracao: int = 0,
        concluida: bool = False,
        categoria: str = ""
        ) -> bool:
        
        missao = Missao(
            missao_id=missao_id,
            nome=nome,
            duracao=duracao,
            concluida=concluida,
            categoria=categoria,
            )
        return self.missao_repository.update(missao)
    