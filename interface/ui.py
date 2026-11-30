from services.serviceRobo import ServiceRobo
from services.missao_service import MissaoService
from services.fabricante_service import FabricanteService
from services.serviceRobo import ServiceRobo

class Ui:

<<<<<<< HEAD
    def __init__(self, missao_service: MissaoService, fabricante_service: FabricanteService, serviceRobo: ServiceRobo):
=======
    def __init__(self, serviceRobo: ServiceRobo, missao_service: MissaoService, fabricante_service: FabricanteService):
>>>>>>> dev

        self.MENU_OPTIONS = [
            (1, "Robô", self.menu_entity_one),
            (2, "Fabricante", self.menu_entity_two),
            (3, "Missão", self.menu_entity_three),
        ]
        
        self.serviceRobo = serviceRobo
        self.missao_service = missao_service
        self.fabricante_service = fabricante_service
        self.serviceRobo = serviceRobo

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
        while True:
            print("\n===== Império dos Robôs =====")
            print("== Robô ==")

            print("""
                    1. Cadastrar Robô
                    0. Voltar
                """)
            opc = int(input("Escolha uma opção (digite o número): "))
                
            match opc:
                case 1:
                    nome = input("Insira o nome: ")
                    anoFabricacao = int(input("Insira o ano de fabricação: "))
                    ligado = True if input("O robô está ligado? (s/n): ").lower() == "s" else False
                    print("\nEscreva exatamente como mostrado, sem acentos ou caracteres especiais")
                    modelo = input("Insira o modelo (OpenIA, Sonny2000, LG360): ")
                    
                    res = self.serviceRobo.create(
                        nome=nome,
                        anoFabricacao=anoFabricacao,
                        ligado=ligado,
                        modelo=modelo
                    )

                    print("[RESULTADO]: " + res)
                
                case 0:
                    break
                
                case _:
                    print("Opção inválida. Tente novamente.")


    def menu_entity_two(self):
        while True:
            print("\n===== Império dos Robôs =====")
            print("= Fabricante ==")
            
            print("""
1. Cadastrar Fabricante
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
                    
                case 2:
                    missao_id = int(input("Insira o ID: "))
                    if missao_id is None:
                        print("Id não informado")
                        continue
                    
                    print(f"A missao de ID {missao_id} será excluída, deseja continuar?")
                    opc = input("(s/N): ").strip().lower()
                    
                    if opc == "s":
                        res = self.missao_service.excluir(missao_id)
                        print(f"[RESULTADO]: " + res)
                        
                    else:
                        print("Operação cancelada")
                        continue
                case 0:
                    break
                case _:
                    print("Opção inválida. Tente novamente.")
