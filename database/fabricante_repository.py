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

            
    def find_all(self):        
        try:
            cur = get_connection()
            cursor = cur.execute("SELECT * FROM fabricante")
            linhas = cursor.fetchall()
            
            fabricantes = []
            for linha in linhas:
                fabricante = Entity(
                    id = linha["id"],
                    nome = linha["nome"],
                    quantidadeRobos = linha["quantidadeRobos"],
                    lido = bool(linha["ativo"]),
                    tecnologia = linha["tecnologia"]
                    
                )
                
                fabricantes.append(fabricante)
            
            return fabricantes
        
        finally:
            conn.close()
            
    
            

