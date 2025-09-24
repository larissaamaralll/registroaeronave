class Aeronave:
    """Representa uma aeronave com modelo, ano e fabricante."""
    def __init__(self, modelo, ano, fabricante):
        self.modelo = modelo
        self.ano = ano
        self.fabricante = fabricante

    def __str__(self):
        return f"Modelo: {self.modelo}, Ano: {self.ano}, Fabricante: {self.fabricante}"

class SistemaAeronaves:
    """Gerencia o cadastro de aeronaves."""
    def __init__(self):
        self.aeronaves = []

    def adicionar_aeronave(self, modelo, ano, fabricante):
        """Adiciona uma nova aeronave ao sistema."""
        try:
            ano = int(ano)
            nova_aeronave = Aeronave(modelo, ano, fabricante)
            self.aeronaves.append(nova_aeronave)
            print(f"Aeronave '{modelo}' adicionada com sucesso.")
            return True, "Aeronave adicionada com sucesso."
        except ValueError:
            return False, "Erro: O ano deve ser um número inteiro."

    def listar_aeronaves(self):
        """Retorna uma lista de todas as aeronaves cadastradas."""
        if not self.aeronaves:
            return "Nenhuma aeronave cadastrada."
        
        lista_formatada = "Lista de Aeronaves:\n"
        for i, aeronave in enumerate(self.aeronaves, 1):
            lista_formatada += f"{i}. {aeronave}\n"
        return lista_formatada


if __name__ == "__main__":
    sistema = SistemaAeronaves()
    sistema.adicionar_aeronave("Boeing 747", 1969, "Boeing")
    sistema.adicionar_aeronave("Airbus A320", 1987, "Airbus")
    
    print("\n--- Lista de Aeronaves ---")
    print(sistema.listar_aeronaves())
    

modelo = input("Digite o modelo: ")
ano = input("Digite o ano: ")
fabricante = input("Digite o fabricante: ")
sucesso, mensagem = sistema.adicionar_aeronave(modelo, ano, fabricante)
print(mensagem)
