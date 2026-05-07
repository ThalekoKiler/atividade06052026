class SessaoView:
    def __init__(self, controller):
        self.controller = controller
    
    def exibir_menu_cadastro(self):
        print("\n--- SISTEMA DE CINEMA: AGENDAR SESSÃO ---")
        try:
            id_f = int(input("ID do Filme: "))
            id_s = int(input("ID da Sala: "))
            horario = input("Horário (AAAA-MM-DD HH:MM): ")
            
            status, mensagem = self.controller.processar_agendamento(id_f, id_s, horario)
            print(f"\n[{status.upper()}] {mensagem}")
        except ValueError:
            print("\n[ERRO] IDs devem ser números inteiros.")
