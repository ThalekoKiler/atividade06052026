class SessaoModel:
    def __init__(self, id_filme, id_sala, horario, publico_total=0, id=None):
        self.id = id
        self.id_filme = id_filme
        self.id_sala = id_sala
        self.horario = horario
        self.publico_total = publico_total