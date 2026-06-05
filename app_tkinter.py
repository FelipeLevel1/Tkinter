import tkinter as tk
from tkinter import ttk, messagebox
from app import app, db  # Reaproveita a estrutura do seu Flask/SQLAlchemy
from app.models.Mission import Mission

class MissionDesktopApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Controle de Missões Espaciais")
        self.root.geometry("800x550")
        self.root.configure(padx=15, pady=15)

        # Variável para rastrear qual ID está selecionado na tabela
        self.selected_mission_id = None

        # --- CONTAINER SUPERIOR: FORMULÁRIO ---
        frame_form = tk.LabelFrame(root, text=" Dados da Missão ", font=("Arial", 10, "bold"), padx=10, pady=10)
        frame_form.pack(fill=tk.X, pady=(0, 15))

        # Organizando os campos em Grid (Linhas e Colunas)
        tk.Label(frame_form, text="Nome da Missão:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.entry_name = tk.Entry(frame_form, width=25)
        self.entry_name.grid(row=0, column=1, pady=5, padx=(0, 20))

        tk.Label(frame_form, text="Estado (State):").grid(row=0, column=2, sticky=tk.W, pady=5)
        self.entry_state = tk.Entry(frame_form, width=25)
        self.entry_state.grid(row=0, column=3, pady=5)

        tk.Label(frame_form, text="Status da Missão:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.entry_status = tk.Entry(frame_form, width=25)
        self.entry_status.grid(row=1, column=1, pady=5, padx=(0, 20))

        # --- CONTAINER DO MEIO: BOTÕES DE AÇÃO ---
        frame_buttons = tk.Frame(root)
        frame_buttons.pack(fill=tk.X, pady=(0, 15))

        self.btn_add = tk.Button(frame_buttons, text="➕ Criar Missão", bg="#2ecc71", fg="white", font=("Arial", 9, "bold"), width=15, command=self.add_mission)
        self.btn_add.pack(side=tk.LEFT, padx=5)

        self.btn_update = tk.Button(frame_buttons, text="🔄 Atualizar Selecionada", bg="#3498db", fg="white", font=("Arial", 9, "bold"), width=20, command=self.update_mission)
        self.btn_update.pack(side=tk.LEFT, padx=5)

        self.btn_delete = tk.Button(frame_buttons, text="🗑️ Deletar Selecionada", bg="#e74c3c", fg="white", font=("Arial", 9, "bold"), width=20, command=self.delete_mission)
        self.btn_delete.pack(side=tk.LEFT, padx=5)

        self.btn_clear = tk.Button(frame_buttons, text="🧹 Limpar Campos", bg="#95a5a6", fg="white", font=("Arial", 9, "bold"), width=15, command=self.clear_fields)
        self.btn_clear.pack(side=tk.RIGHT, padx=5)

        # --- CONTAINER INFERIOR: TABELA (TREEVIEW) ---
        frame_table = tk.LabelFrame(root, text=" Missões Cadastradas ", font=("Arial", 10, "bold"), padx=5, pady=5)
        frame_table.pack(fill=tk.BOTH, expand=True)

        # Configuração das Colunas da Tabela
        columns = ("id", "name", "mission_state", "status")
        self.tree = ttk.Treeview(frame_table, columns=columns, show="headings")
        
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Nome")
        self.tree.heading("mission_state", text="Estado da Missão")
        self.tree.heading("status", text="Status")

        self.tree.column("id", width=50, anchor=tk.CENTER)
        self.tree.column("name", width=250)
        self.tree.column("mission_state", width=150)
        self.tree.column("status", width=150)

        # Barra de rolagem para a tabela
        scrollbar = ttk.Scrollbar(frame_table, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Vincula o clique na linha da tabela para preencher o formulário automaticamente
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        # Carrega os dados iniciais do banco
        self.load_data()

    # C - CREATE (Adicionar)
    def add_mission(self):
        name = self.entry_name.get()
        state = self.entry_state.get()
        status = self.entry_status.get()

        if not name or not state or not status:
            messagebox.showwarning("Campos Vazios", "Por favor, preencha o Nome, Estado e Status.")
            return

        with app.app_context():
            # Passando valores padrões/fictícios para as outras colunas que seu banco exige
            nova_missao = Mission(
                name=name,
                release_date=2026.0,
                endpoint=1.0,
                mission_state=state,
                crew=0,
                payload=0.0,
                duration=0.0,
                cast=0,
                status=status
            )
            db.session.add(nova_missao)
            db.session.commit()

        messagebox.showinfo("Sucesso", "Missão adicionada com sucesso!")
        self.clear_fields()
        self.load_data()

    # R - READ (Listar na Tabela)
    def load_data(self):
        # Limpa as linhas atuais da tela para não duplicar
        for item in self.tree.get_children():
            self.tree.delete(item)

        with app.app_context():
            missions = Mission.query.all()
            for m in missions:
                # Insere cada linha na tabela do Tkinter
                self.tree.insert("", tk.END, values=(m.id, m.name, m.mission_state, m.status))

    # U - UPDATE (Atualizar)
    def update_mission(self):
        if not self.selected_mission_id:
            messagebox.showwarning("Aviso", "Selecione uma missão na tabela abaixo primeiro!")
            return

        with app.app_context():
            missao = Mission.query.get(self.selected_mission_id)
            if missao:
                missao.name = self.entry_name.get()
                missao.mission_state = self.entry_state.get()
                missao.status = self.entry_status.get()
                db.session.commit()
                messagebox.showinfo("Sucesso", "Missão atualizada com sucesso!")
            else:
                messagebox.showerror("Erro", "Missão não encontrada.")

        self.clear_fields()
        self.load_data()

    # D - DELETE (Excluir)
    def delete_mission(self):
        if not self.selected_mission_id:
            messagebox.showwarning("Aviso", "Selecione uma missão na tabela abaixo primeiro!")
            return

        resposta = messagebox.askyesno("Confirmar", f"Tem certeza que deseja deletar a missão ID {self.selected_mission_id}?")
        if resposta:
            with app.app_context():
                # Usa o próprio método delete_mission que você já tinha construído no seu Model!
                Mission.delete_mission(self.selected_mission_id)
            
            messagebox.showinfo("Deletado", "Missão removida com sucesso!")
            self.clear_fields()
            self.load_data()

    # Função Auxiliar: Executada ao clicar em uma linha da tabela
    def on_row_select(self, event):
        selected_item = self.tree.selection()
        if not selected_item:
            return

        # Pega os dados da linha selecionada
        item_values = self.tree.item(selected_item[0], "values")
        
        self.selected_mission_id = item_values[0] # Guarda o ID

        # Limpa os campos de texto e joga os valores da linha neles
        self.entry_name.delete(0, tk.END)
        self.entry_name.insert(0, item_values[1])

        self.entry_state.delete(0, tk.END)
        self.entry_state.insert(0, item_values[2])

        self.entry_status.delete(0, tk.END)
        self.entry_status.insert(0, item_values[3])

    # Função Auxiliar: Limpa o formulário
    def clear_fields(self):
        self.selected_mission_id = None
        self.entry_name.delete(0, tk.END)
        self.entry_state.delete(0, tk.END)
        self.entry_status.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app_desktop = MissionDesktopApp(root)
    root.mainloop()