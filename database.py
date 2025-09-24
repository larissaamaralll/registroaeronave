import sqlite3

class SistemaAeronavesDB:
    """Gerencia o cadastro de aeronaves usando um banco de dados SQLite."""

    def __init__(self, db_file="aeronaves.db"):
        """Inicia a conexão com o banco de dados e cria a tabela se ela não existir."""
        self.conn = sqlite3.connect(db_file)
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        """Cria a tabela 'aeronaves' no banco de dados."""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS aeronaves (
                id INTEGER PRIMARY KEY,
                modelo TEXT NOT NULL,
                ano INTEGER NOT NULL,
                fabricante TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def adicionar_aeronave(self, modelo, ano, fabricante):
        """Adiciona uma nova aeronave à tabela."""
        try:
            self.cursor.execute("""
                INSERT INTO aeronaves (modelo, ano, fabricante) VALUES (?, ?, ?)
            """, (modelo, ano, fabricante))
            self.conn.commit()
            return True, "Aeronave adicionada com sucesso."
        except sqlite3.Error as e:
            return False, f"Erro ao adicionar aeronave: {e}"

    def listar_aeronaves(self):
        self.cursor.execute("SELECT modelo, ano, fabricante FROM aeronaves")
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()

# Exemplo de uso
if __name__ == "__main__":
    sistema_db = SistemaAeronavesDB()
    

    sucesso, mensagem = sistema_db.adicionar_aeronave("Embraer E190", 2004, "Embraer")
    print(mensagem)

    print("\n--- Aeronaves Cadastradas ---")
    aeronaves = sistema_db.listar_aeronaves()
    for aeronave in aeronaves:
        print(f"Modelo: {aeronave[0]}, Ano: {aeronave[1]}, Fabricante: {aeronave[2]}")
        
    sistema_db.close()
