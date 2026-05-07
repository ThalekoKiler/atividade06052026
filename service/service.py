from model.model import SessaoModel
from repository.repository import SessaoRepository

class SessaoService:
    def __init__(self, repository: SessaoRepository):
        self.repository = repository
    
    def criar_sessao(self, id_filme, id_sala, horario):
        nova_sessao = SessaoModel(id_filme, id_sala, horario)
        self.repository.salvar(nova_sessao)
        return "Sessão agendada com sucesso!"