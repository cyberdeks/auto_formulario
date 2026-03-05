import tkinter as tk
from tkinter import filedialog
from automacao import executar_automacao
from tkinter import messagebox

class Aplicacao:

    def __init__(self):

        self.janela = tk.Tk()
        self.janela.title("Automação de Formulário")
        self.janela.geometry("400x150")

        self.widgets()

        self.janela.mainloop() 

    def widgets(self):

        self.botao_selecionar = tk.Button(self.janela, text="Selecionar Arquivo", command=self.selecionar_arquivo)
        self.botao_selecionar.pack(pady=10)

        self.entry_caminho = tk.Entry(self.janela, width=60)
        self.entry_caminho.pack()

        self.botao_executar = tk.Button(self.janela, text="Iniciar Automação", command=self.iniciar_automacao)
        self.botao_executar.pack(pady=25)
    
    def selecionar_arquivo(self):

        self.arquivo_origem = filedialog.askopenfilename(filetypes=[("Arquivos Excel", "*.xlsx")])
        self.entry_caminho.delete(0, tk.END)

        if self.arquivo_origem == "":
            self.entry_caminho.insert(0, "Nenhum arquivo selecionado!")
        else:
            self.entry_caminho.insert(0, self.arquivo_origem)

    def iniciar_automacao(self):

        caminho = self.entry_caminho.get()
        executar_automacao(caminho)
        
        messagebox.showinfo("Sucesso", "Dados cadastrados com sucesso!")