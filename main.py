from interface.ui import Ui
from install import  install
from database.missao_repository import MissaoRepository
from services.missao_service import MissaoService
from database.fabricante_repository import FabricanteRepository
from services.fabricante_service import FabricanteService

def main():
    install()
    ui = Ui(
        missao_service=MissaoService(MissaoRepository()),
        fabricante_service=FabricanteService(FabricanteRepository())
    )
    ui.show()

if __name__ == "__main__":
    main()
