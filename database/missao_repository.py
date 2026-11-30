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