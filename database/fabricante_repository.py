from database.connection import get_db_connection
from entities.fabricante import Fabricante

class FabricanteRepository:
    def __init__(self):
        self.conn = get_db_connection()

    def criar(self, fabricante: Fabricante):
        try:
            cur = self.conn.cursor()
            cur.execute("""
                INSERT INTO fabricante (nome, quantidadeRobos, ativo, tecnologia)
                VALUES (?, ?, ?, ?)
            """, (
                fabricante.nome,
                fabricante.quantidadeRobos,
                fabricante.ativo,
                fabricante.tecnologia
            ))
            self.conn.commit()
        except Exception:
             self.conn.rollback()
             raise Exception("ERRO AO CRIAR FABRICANTE NO BANCO")



    def update(self, fabricante: Fabricante) -> bool:
        connection = get_db_connection()
        
        try:
            cursor = connection.execute(
                """
                UPDATE fabricante
                SET nome = ?, quantidadeRobos = ?, ativo = ?, tecnologia = ?
                WHERE id = ?
                """,
                (
                    fabricante.nome,
                    fabricante.quantidadeRobos,
                    fabricante.ativo,
                    fabricante.tecnologia,
                    fabricante.id
                    ),
                )
        
            connection.commit()
            return cursor.rowcount>0
        finally:
            connection.close()