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
        
        
    def update(self, robo: Robo) -> bool: 
        try:
            cur = self.conn.cursor()
            cur.execute(
                """
                UPDATE robos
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
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            raise Exception(f"ERRO AO ATUALIZAR O BANCO: {e}")
            
    def sugestao(self):
        try:
            cur = self.conn.cursor()
            cur.execute(
            """
            SELECT modelo
            FROM robo
            ORDER BY id
            """
            )
            
            linhas = cur.fetchall()
            
            return [
                Robo(
                    modelo=linha["modelo"],
                    )
                for linha in linhas
                ]
        
            
        finally:
            self.conn.commit()