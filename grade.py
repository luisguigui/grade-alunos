import customtkinter as ctk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import json
import os

# --- CAMADA DE DADOS (MODEL) ---
class AcademicDatabase:
    FILE = "database_alunos.json"

    @staticmethod
    def salvar(dados):
        with open(AcademicDatabase.FILE, "w", encoding="utf-8") as f:
            json.dump(dados, f, indent=4)

    @staticmethod
    def carregar():
        if os.path.exists(AcademicDatabase.FILE):
            with open(AcademicDatabase.FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

# --- CAMADA DE LÓGICA (CONTROLLER) ---
class AcademicController:
    @staticmethod
    def calcular_status(n1, n2):
        media = (n1 + n2) / 2
        status = "APROVADO" if media >= 7 else "EXAME"
        return round(media, 2), status

# --- CAMADA DE INTERFACE (VIEW) ---
class AcademicApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Academic Pro Manager - Enterprise Edition")
        self.geometry("950x750")
        ctk.set_appearance_mode("dark")

        # Inicialização
        self.alunos_dados = AcademicDatabase.carregar()
        
        self.setup_ui()
        self.renderizar_lista()

    def setup_ui(self):
        # Título
        ctk.CTkLabel(self, text="🎓 Dashboard Acadêmico", font=("Roboto", 30, "bold")).pack(pady=20)

        # Formulário
        self.form_frame = ctk.CTkFrame(self, corner_radius=15)
        self.form_frame.pack(padx=30, pady=10, fill="x")

        self.ent_nome = ctk.CTkEntry(self.form_frame, placeholder_text="Nome do Aluno", width=250, height=40)
        self.ent_nome.grid(row=0, column=0, padx=15, pady=20)

        self.ent_n1 = ctk.CTkEntry(self.form_frame, placeholder_text="Nota 1", width=100, height=40)
        self.ent_n1.grid(row=0, column=1, padx=5, pady=20)

        self.ent_n2 = ctk.CTkEntry(self.form_frame, placeholder_text="Nota 2", width=100, height=40)
        self.ent_n2.grid(row=0, column=2, padx=5, pady=20)

        self.btn_add = ctk.CTkButton(self.form_frame, text="REGISTRAR", fg_color="#2ecc71", 
                                     hover_color="#27ae60", font=("Roboto", 13, "bold"),
                                     command=self.adicionar_aluno)
        self.btn_add.grid(row=0, column=3, padx=10, pady=20)

        self.btn_stats = ctk.CTkButton(self.form_frame, text="📊 PERFORMANCE", fg_color="#3498db", 
                                       font=("Roboto", 13, "bold"), command=self.abrir_grafico)
        self.btn_stats.grid(row=0, column=4, padx=10, pady=20)

        # Relatório
        self.list_frame = ctk.CTkScrollableFrame(self, label_text="RELATÓRIO DE PERFORMANCE", 
                                                 label_font=("Roboto", 14, "bold"))
        self.list_frame.pack(padx=30, pady=20, fill="both", expand=True)

    def adicionar_aluno(self):
        nome = self.ent_nome.get().strip()
        n1_raw = self.ent_n1.get().replace(",", ".")
        n2_raw = self.ent_n2.get().replace(",", ".")

        # Validações Profissionais
        if not nome:
            messagebox.showwarning("Erro", "O nome do aluno é obrigatório!")
            return

        try:
            v1, v2 = float(n1_raw), float(n2_raw)
            if not (0 <= v1 <= 10 and 0 <= v2 <= 10):
                raise ValueError("Fora do intervalo")

            # Uso da Lógica Separada
            media, status = AcademicController.calcular_status(v1, v2)
            
            # Armazenamento
            novo_aluno = {"nome": nome, "media": media, "status": status}
            self.alunos_dados.append(novo_aluno)
            AcademicDatabase.salvar(self.alunos_dados)

            # Update UI
            self.renderizar_linha(novo_aluno)
            self.limpar_campos()

        except ValueError:
            messagebox.showerror("Erro", "Insira notas válidas entre 0 e 10!")

    def renderizar_linha(self, aluno):
        cor_status = "#2ecc71" if aluno['status'] == "APROVADO" else "#f1c40f"
        row = ctk.CTkFrame(self.list_frame, fg_color="#2b2b2b", height=50)
        row.pack(fill="x", pady=3, padx=5)

        ctk.CTkLabel(row, text=aluno['nome'], width=250, anchor="w", font=("Roboto", 14)).pack(side="left", padx=15)
        ctk.CTkLabel(row, text=f"MÉDIA: {aluno['media']}", width=150, font=("Consolas", 14)).pack(side="left")
        ctk.CTkLabel(row, text=aluno['status'], text_color=cor_status, font=("Roboto", 12, "bold")).pack(side="right", padx=20)

    def renderizar_lista(self):
        for aluno in self.alunos_dados:
            self.renderizar_linha(aluno)

    def limpar_campos(self):
        self.ent_nome.delete(0, "end")
        self.ent_n1.delete(0, "end")
        self.ent_n2.delete(0, "end")
        self.focus()

    def abrir_grafico(self):
        if not self.alunos_dados:
            messagebox.showwarning("Aviso", "Não há dados para gerar estatísticas!")
            return

        win = ctk.CTkToplevel(self)
        win.title("Análise de Performance")
        win.geometry("550x600")
        win.attributes("-topmost", True)

        # Lógica de processamento
        aprovados = sum(1 for a in self.alunos_dados if a['status'] == "APROVADO")
        exame = len(self.alunos_dados) - aprovados

        # Matplotlib com tema Dark
        fig, ax = plt.subplots(figsize=(6, 6), facecolor="#242424")
        ax.pie([aprovados, exame], labels=['Aprovados', 'Exame'], autopct='%1.1f%%', 
               startangle=140, colors=['#2ecc71', '#e74c3c'], 
               textprops={'color': "w", 'weight': 'bold', 'size': 12}, pctdistance=0.8)
        
        # Círculo central para transformar em Donut (estilo moderno)
        centre_circle = plt.Circle((0,0), 0.70, fc='#242424')
        fig.gca().add_artist(centre_circle)

        ax.set_title("Status Geral da Turma", color="white", pad=20, size=18, weight='bold')

        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=20)

if __name__ == "__main__":
    app = AcademicApp()
    app.mainloop()