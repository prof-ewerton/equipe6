from database.connection import get_db_connection
from entities.robo import Robo

class RoboRepository:
    def __init__(self):
        self.conn = get_db_connection()
        
    def criar(self, robo: Robo):
        try:
            cur = self.conn.cursor()
            
            cur.execute(f"""
                INSERT INTO robo VALUES
                (NULL, '{robo.nome}', {robo.anoFabricacao}, {robo.ligado}, '{robo.modelo}')
            """)
            
            self.conn.commit()
        except Exception:
            self.conn.rollback()
            raise Exception("ERRO AO CRIAR NO BANCO")
        
        
    def update(self, robo: Entity) -> bool:
        connection = get_connection()
        
        try:
            cursor = connection.execute(
                """
                UPDATE discos
                SET nome = ?, anoFabricacao = ?, ligado = ?, modelo = ?
                WHERE id = ?
                """,
                (
                    robo.nome,
                    robo.anoFabricacao,
                    robo.ligado,
                    robo.modelo,
                    robo.id
                    ),
                )
            connection.commit()
            return cursor.rowcount>0
        finally:
            connection.close()