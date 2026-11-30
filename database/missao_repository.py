from database.connection import get_db_connection
from entities.missao import Missao

class MissaoRepository:
    def __init__(self):
        self.conn = get_db_connection()
        
    def criar(self, missao: Missao):
        try:
            cur = self.conn.cursor()
            
            cur.execute(f"""
                INSERT INTO missao VALUES
                (NULL, '{missao.nome}', {missao.duracao}, {missao.concluida}, '{missao.categoria}')
            """)
            
            self.conn.commit()
        except Exception:
            self.conn.rollback()
            raise Exception("ERRO AO CRIAR NO BANCO")
        
    def excluir(self, missao_id):
        try:
            cur = self.conn.cursor()
            
            if not self._verifica_existencia(missao_id):
                raise Exception(f"Missão com ID {missao_id} não existe")
            
            cur.execute(f"""
                DELETE FROM missao WHERE id = {missao_id}
            """)
            
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise Exception(f"ERRO AO EXCLUIR DO BANCO: {e}")
        
    def excluir_varios(self, criterio: str | bool | int):
        try:
            cur = self.conn.cursor()
            
            if isinstance(criterio, str):
                cur.execute(f"delete from missao where categoria = '{criterio}'")
            elif isinstance(criterio, bool):
                cur.execute(f"delete from missao where concluida = {criterio}")
            elif isinstance(criterio, int):
                cur.execute(f"delete from missao where duracao > {criterio}")
                
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise Exception(f"ERRO AO EXCLUIR VARIOS DO BANCO: {e}")
    
    def verifica_qtd(self, criterio):
        try:
            cur = self.conn.cursor()
            
            if isinstance(criterio, str):
                cur.execute(f"select * from missao where categoria = '{criterio}'")
            elif isinstance(criterio, bool):
                cur.execute(f"select * from missao where concluida = {criterio}")
            elif isinstance(criterio, int):
                cur.execute(f"select * from missao where duracao > {criterio}")
                
            self.conn.commit()
            
            return len(cur.fetchall())
        except Exception:
            self.conn.rollback()
            raise Exception()
    
    def _verifica_existencia(self, missao_id):
        try:
            cur = self.conn.cursor()
            
            cur.execute(f"SELECT * FROM missao WHERE id = {missao_id}")
            if len(cur.fetchall()) == 0:
                return False
                
            self.conn.commit()
            return True
        except Exception:
            self.conn.rollback()
            return False
