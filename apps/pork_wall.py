#!/usr/bin/env python3
import tkinter as tk
from tkinter import filedialog
import subprocess, os

CONF = os.path.expanduser("~/.config/porkos_wall")
WALL_DIR = os.path.expanduser("~/PorkOS-Release/wallpapers")

def aplicar(caminho):
    if caminho and os.path.isfile(caminho):
        os.makedirs(os.path.dirname(CONF), exist_ok=True)
        with open(CONF, "w") as f:
            f.write(caminho)
        subprocess.Popen(["feh", "--bg-fill", caminho])

root = tk.Tk()
root.title("🐽 PorkWall — Papel de Parede")
root.geometry("380x260")
root.configure(bg="#141417")
root.resizable(False, False)

tk.Label(root, text="Papel de Parede — Pork OS", font=("Sans", 12, "bold"), fg="#F4B8C8", bg="#141417").pack(pady=(14, 8))

lista = tk.Listbox(root, bg="#1E1E24", fg="#ECECEC", selectbackground="#F4B8C8", selectforeground="#141417", bd=0, highlightthickness=0, font=("Sans", 10))
lista.pack(fill="both", expand=True, padx=18, pady=4)

arquivos = sorted([f for f in os.listdir(WALL_DIR) if f.lower().endswith((".png", ".jpg", ".jpeg"))])
for arq in arquivos:
    lista.insert("end", arq)

def aplicar_lista():
    sel = lista.curselection()
    if sel:
        aplicar(os.path.join(WALL_DIR, lista.get(sel[0])))

def escolher_arquivo():
    arq = filedialog.askopenfilename(title="Escolher Imagem", filetypes=[("Imagens", "*.png *.jpg *.jpeg")])
    if arq:
        aplicar(arq)

botoes = tk.Frame(root, bg="#141417")
botoes.pack(pady=12)
tk.Button(botoes, text="Aplicar Selecionado", command=aplicar_lista, bg="#F4B8C8", fg="#141417", relief="flat", padx=10, pady=4, font=("Sans", 9, "bold")).pack(side="left", padx=5)
tk.Button(botoes, text="Procurar Pasta...", command=escolher_arquivo, bg="#26262E", fg="#FFFFFF", relief="flat", padx=10, pady=4, font=("Sans", 9)).pack(side="left", padx=5)

root.mainloop()
