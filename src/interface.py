import threading
import queue
import os
import sys
import subprocess

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from src.manipulador import consolidate_excel_files

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Consolidador de Faturas")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        self.source_path = tk.StringVar()
        self.destination_path = tk.StringVar()
        self.output_filename = tk.StringVar(value="faturas_consolidadas")
        
        self.result_queue = queue.Queue()

        self.create_frames()
        
        # Iniciar o processo
        self.show_frame("source")

    def create_frames(self):
        # Frame 1
        self.frame_source = tk.Frame(self.root, padx=20, pady=20)
        tk.Label(self.frame_source, text="Selecione a pasta com os arquivos Excel.", font=("Helvetica", 14, "bold"), wraplength=460).pack(pady=(0, 10))
        tk.Button(self.frame_source, text="Escolher Pasta de Origem", command=self.select_source_folder).pack(fill="x", ipady=5, pady=10)
        self.source_path.set("Nenhuma pasta selecionada...")

        # Frame 2
        self.frame_dest = tk.Frame(self.root, padx=20, pady=20)
        tk.Label(self.frame_dest, text="Selecione onde salvar o arquivo final.", font=("Helvetica", 14, "bold")).pack(pady=(0, 10))
        tk.Button(self.frame_dest, text="Escolher Pasta de Destino", command=self.select_destination_folder).pack(fill="x", ipady=5, pady=10)
        tk.Label(self.frame_dest, text="Nome do arquivo de saída:").pack(fill="x", anchor="w", pady=(10, 0))
        tk.Entry(self.frame_dest, textvariable=self.output_filename).pack(fill="x")
        self.destination_path.set("Nenhuma pasta selecionada...")
        self.btn_start = tk.Button(self.frame_dest, text="Iniciar Consolidação", bg="#4CAF50", fg="white", font=("Helvetica", 10, "bold"), command=self.start_consolidation, state="disabled")
        self.btn_start.pack(fill="x", ipady=5, pady=20)

        # Frame 3
        self.frame_process = tk.Frame(self.root, padx=20, pady=20)
        tk.Label(self.frame_process, text="Processando... Por favor, aguarde.", font=("Helvetica", 14, "bold")).pack(pady=20)
        self.progressbar = ttk.Progressbar(self.frame_process, mode='indeterminate')
        self.progressbar.pack(fill="x", pady=10)

        # Frame 4
        self.frame_result = tk.Frame(self.root, padx=20, pady=20)
        self.result_label = tk.Label(self.frame_result, text="", font=("Helvetica", 10), wraplength=460)
        self.result_label.pack(pady=20)
        tk.Button(self.frame_result, text="Abrir pasta com arquivo final", command=lambda: self.open_folder(self.destination_path.get())).pack(fill="x", ipady=5, pady=10)

    def show_frame(self, frame_name):
        self.frame_source.pack_forget()
        self.frame_dest.pack_forget()
        self.frame_process.pack_forget()
        self.frame_result.pack_forget()

        if frame_name == "source":
            self.frame_source.pack(fill="both", expand=True)
        elif frame_name == "dest":
            self.frame_dest.pack(fill="both", expand=True)
        elif frame_name == "process":
            self.frame_process.pack(fill="both", expand=True)
        elif frame_name == "result":
            self.frame_result.pack(fill="both", expand=True)
            
    def check_paths(self):
        if "Nenhuma pasta" not in self.source_path.get() and "Nenhuma pasta" not in self.destination_path.get():
            self.btn_start.config(state="normal")
        else:
            self.btn_start.config(state="disabled")

    def select_source_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.source_path.set(folder_selected)
            self.show_frame("dest")
            self.check_paths()

    def select_destination_folder(self):
        folder_selected = filedialog.askdirectory()
        if folder_selected:
            self.destination_path.set(folder_selected)
            self.check_paths()

    def start_consolidation(self):
        self.show_frame("process")
        self.progressbar.start(10)
        
        source = self.source_path.get()
        dest = self.destination_path.get()
        filename = self.output_filename.get()
        
        # Criar e iniciar a thread que executa a função pesada
        self.work_thread = threading.Thread(
            target=lambda: self.worker_function(source, dest, filename)
        )
        self.work_thread.start()
        
        # Agendar a verificação da fila de resultados
        self.root.after(100, self.check_result_queue)

    def worker_function(self, source, dest, filename):
        result = consolidate_excel_files(source, dest, filename)
        self.result_queue.put(result)

    def check_result_queue(self):
        try:
            message = self.result_queue.get_nowait()
            # a thread terminou
            self.progressbar.stop()
            self.result_label.config(text=message)
            self.show_frame("result")
        except queue.Empty:
            # a thread ainda está rodando
            self.root.after(100, self.check_result_queue)

    def open_folder(self, path):
        try:
            if sys.platform == "win32":
                os.startfile(path)
            elif sys.platform == "darwin": # macOS
                subprocess.Popen(["open", path])
            else: # linux
                subprocess.Popen(["xdg-open", path])
        except Exception as e:
            messagebox.showerror("Erro ao Abrir Pasta", f"Não foi possível abrir a pasta:\n{path}\n\nErro: {e}")

def run_app():
    root = tk.Tk()
    app = App(root)
    root.mainloop()