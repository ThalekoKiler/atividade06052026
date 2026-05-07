import sqlite3
from model.model import SessaoModel

class SessaoRepository:
    def __init__(self):
        self.conn = sqlite3.connect('cinema.db')
        self.cursor = self.conn.cursor()
        self._criar_tabela()
    
    def _criar_tabela(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS sessoes 
            (id INTEGER PRIMARY KEY, id_filme INTEGER, id_sala INTEGER, horario TEXT, publico INTEGER)''')
        self.conn.commit()

    def salvar(self, sessao: SessaoModel):
        self.cursor.execute("INSERT INTO sessoes (id_filme, id_sala, horario, publico) VALUES (?, ?, ?, ?)",
                            (sessao.id_filme, sessao.id_sala, sessao.horario, sessao.publico_total))
        self.conn.commit()
