from services.missao_service import MissaoService
from services.fabricante_service import FabricanteService

class Ui:

    def __init__(self, missao_service: MissaoService, fabricante_service: FabricanteService):

        self.MENU_OPTIONS = [
            (2, "Fabricante", self.menu_entity_two),
            (3, "Missão", self.menu_entity_three),
        ]
        
        self.missao_service = missao_service
        self.fabricante_service = fabricante_service

    def show(self):
        while True:
            print("\n===== Império dos Robôs =====")

            # Exibe as opções dinamicamente
            for number, description, action in self.MENU_OPTIONS:
                print(f"{number} - {description}")

            print("0 - Sair")

            option = input("Escolha uma opção: ")

            if option == "0":
                print("Encerrando...")
                break

            selected = False

            for item in self.MENU_OPTIONS:
                if str(item[0]) == option:
                    item[2]()
                    selected = True
                    break
            
            if not selected:
                print("Opção inválida. Tente novamente.")

    def menu_entity_one(self):
        print("\n===== TEMA DA EQUIPE =====")
        print("= Entidade do Estudante ==")

    def menu_entity_two(self):
        while True:
            print("\n===== Império dos Robôs =====")
            print("= Fabricante ==")
            
            print("""
1. Cadastrar Fabricante
2. Pesquisar Registro
0. Voltar
            """)
            opc = int(input("Escolha uma opção (digite o número): "))
            
            match opc:
                case 1:
                    nome = input("Insira o nome: ")
                    quantidade_robos = int(input("Insira a quantidade de robôs: "))
                    ativo = True if input("O fabricante está ativo? (s/N): ").lower() == "s" else False
                    print("\nEscreva exatamente como mostrado, sem acentos ou caracteres especiais (ç)")
                    tecnologia = input("Insira a tecnologia (ia, nanotecnologia, mecanica): ")
                    
                    res = self.fabricante_service.criar(
                        nome=nome,
                        quantidadeRobos=quantidade_robos,
                        ativo=ativo,
                        tecnologia=tecnologia
                    )
                case 2:
                    fabricante = self.services.list()
                    if not fabricante:
                        print("Não há fabricante cadastro.")
                    else :
                        print("-- Lista de fabricante --")
                        for f in fabricante:
                            situacao = "ativo" if f.ativo else "Não esta ativo"
                            print(f"ID: {f.id} | Nome: {f.nome} | quantidadeRobos: {f.quantidadeRobos} | Ativo: {situacao} | Tecnologia: {f.tecnologia} ")
                    
                    print("[RESULTADO]: " + res)
                case 0:
                    break
                case _:
                    print("Opção inválida. Tente novamente.")
        
    def menu_entity_three(self):
        while True:
            print("\n===== Império dos Robôs =====")
            print("= Missão ==")
            
            print("""
1. Cadastrar Missão
0. Voltar
            """)
            opc = int(input("Escolha uma opção (digite o número): "))
            
            match opc:
                case 1:
                    nome = input("Insira o nome: ")
                    duracao = int(input("Insira a duração: "))
                    concluida = True if input("A missão foi concluída? (s/N): ").lower() == "s" else False
                    print("\nEscreva exatamente como mostrado, sem acentos ou caracteres especiais (ç)")
                    categoria = input("Insira a categoria (combate, exploracao, resgate): ").lower()
                    
                    res = self.missao_service.criar(
                        nome=nome,
                        duracao=duracao,
                        concluida=concluida,
                        categoria=categoria
                    )
                    
                    print("[RESULTADO]: " + res)
                case 0:
                    break
                case _:
                    print("Opção inválida. Tente novamente.")
