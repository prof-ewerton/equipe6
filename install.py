from database.connection import get_db_connection

def install():           
    try:
        conn = get_db_connection()
        cur = conn.cursor()
                
        # Entidade Missãoo
        cur.execute("""
            CREATE TABLE IF NOT EXISTS missao (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome VARCHAR NOT NULL DEFAULT '',
                duracao INTEGER NOT NULL DEFAULT 0,
                concluida BOOLEAN DEFAULT FALSE,
                categoria VARCHAR NOT NULL DEFAULT ''
            )
        """)
        
        # Entidade Robô
        cur.execute("""
                CREATE TABLE IF NOT EXISTS robos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    anoFabricacao INTEGER NOT NULL,
                    ligado BOOLEAN NOT NULL DEFAULT FALSE,
                    modelo TEXT NOT NULL DEFAULT ''

                )
            """)
        
        # Entidade Fabricante
        cur.execute("DROP TABLE IF EXISTS fabricante")
        cur.execute("""
            CREATE TABLE IF NOT EXISTS fabricante(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                quantidadeRobos INT NOT NULL DEFAULT 0,
                ativo BOOLEAN NOT NULL DEFAULT FALSE,
                tecnologia TEXT NOT NULL
                )
            """)
        
        
        cur.execute("SELECT COUNT(*) FROM missao")
        missao_ct = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM robos")
        robos_ct = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM fabricante")
        fabricante_ct = cur.fetchone()[0]
        if missao_ct != 0 or robos_ct != 0:
            cur.execute("DELETE FROM missao")
            cur.execute("DELETE FROM robos")
            
            
        cur.executemany("""
            INSERT INTO missao (nome, duracao, concluida, categoria)
            VALUES (?, ?, ?, ?)
        """, [
            ('missao 1', 5, False, 'combate'),
            ('missao 2', 7, True , 'combate'),
            ('missao 3', 3, False, 'exploracao'),
            ('missao 4', 5, False, 'resgate'),
            ('missao 5', 10, True , 'combate'),
        ])
        
        cur.executemany("""
            INSERT INTO robos (nome, anoFabricacao, ligado, modelo)
            VALUES (?, ?, ?, ?)
        """, [
            ("Rodolfo", 2002, False, "Sony3000"),
            ("Neon", 2026, True, "TechEvolution2.0"),
            ("Doroteia", 1999, False, "LG4000"),
            ("Siri", 2015, True, "AppleTech360"),
            ("Lenovan", 1985, False, "QuadraTecnon"),
        ])
        
        cur.executemany("""
            INSERT INTO fabricante (nome, quantidadeRobos, ativo, tecnologia)
            VALUES (?, ?, ?, ?)
        """, [
            ("factory", 2, True, "ia"),
            ("mercedes", 4, True, "mecanica"),
            ("toyota", 3, False, "nanotecnologia"),
            ("mercedes", 4, True, "ia"),
            ("arco vita", 5, False, "mecanica")
        ])
        
        conn.commit()
        
    except Exception:
        conn.rollback()
        
    finally:
        conn.close()
    
if __name__ == "__main__":
    install()

