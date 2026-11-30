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
<<<<<<< HEAD

    
    def update(self, missao: Missao) -> bool:
        connection = get_db_connection()
        
        try:
            cursor = connection.execute(
                """
                UPDATE missao
                SET nome = ?, duracao = ?, concluida = ?, categoria = ?
                WHERE id = ?
                """,
                (
                    missao.nome,
                    missao.duracao,
                    missao.concluida,
                    missao.categoria,
                    missao.id
                    ),
                )
        
            connection.commit()
            return cursor.rowcount>0
        finally:
            connection.close()
=======
        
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
>>>>>>> muliroZ/feat/excluir-registro
