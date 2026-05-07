from service.service import SessaoService

class SessaoController:
    def __init__(self, service: SessaoService):
        self.service = service

    def processar_agendamento(self, id_filme, id_sala, horario):
        try:
            resultado = self.service.criar_sessao(id_filme, id_sala, horario)
            return "Sucesso", resultado
        except Exception as e:
            return "Erro", str(e)