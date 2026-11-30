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
        
    def excluir(self, missao_id):
        if missao_id is None:
            return "Id obrigatório"
        
        try:
            self.repo.excluir(missao_id)
            return f"Registro com id {missao_id} excluído com sucesso"
        except Exception as e:
            return f"{e}"
        
    def excluir_varios(self, criterio):
        try:
            qtd = self.verifica_qtd(criterio)
            if qtd < 0:
                return "Erro ao excluir registros"
            
            print(f"Quantidade de registros a serem excluídos: {qtd}")
            confirmacao = input("Deseja continuar (s/N): ").lower()
            
            if confirmacao == "s":
                self.repo.excluir_varios(criterio)
                return "Registros excluídos com sucesso"
            
            return "Operação cancelada"
   
        except Exception:
            return "Erro ao excluir registros"
        
    def verifica_qtd(self, criterio):
        try:
            return self.repo.verifica_qtd(criterio)
        except Exception:
            return -1
