from repository.repository import SessaoRepository
from service.service import SessaoService
from controller.controller import SessaoController
from view.view import SessaoView

if __name__ == "__main__":
    repo = SessaoRepository()
    service = SessaoService(repo)
    controller = SessaoController(service)
    view = SessaoView(controller)
    view.exibir_menu_cadastro()