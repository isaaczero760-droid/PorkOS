#!/usr/bin/env python3
import tkinter as tk, subprocess, os

BASE = "/opt/PorkOS" if os.path.exists("/opt/PorkOS") else os.path.expanduser("~/PorkOS-Release")
APPS = [
    ("🐽  Pork Bazaar (Loja)", ["python3", f"{BASE}/apps/pork_bazaar.py"]),
    ("💻  PorkTerm (Terminal)", ["pork-term"]),
    ("📁  Arquivos", ["thunar"]),
    ("🌐  Navegador Web", ["firefox"]),
    ("🍷  Pork Wine Engine", ["pork-term", "-e", f"python3 {BASE}/apps/pork_wine.py"]),
    ("🎨  Papel de Parede", ["python3", f"{BASE}/apps/pork_wall.py"]),
    ("📶  Configurar Wi-Fi", ["pork-term", "-e", "nmtui"]),
]

root = tk.Tk()
root.overrideredirect(True)
root.geometry("300x410+6+34")
root.configure(bg="#18181E")
root.attributes("-topmost", True)

search_var = tk.StringVar()
entry = tk.Entry(root, textvariable=search_var, bg="#24242E", fg="#FFFFFF", insertbackground="#FFFFFF", relief="flat", font=("Sans", 11))
entry.pack(fill="x", padx=12, pady=(12, 8), ipady=5)

lista_frame = tk.Frame(root, bg="#18181E")
lista_frame.pack(fill="both", expand=True, padx=12)

def filtrar(*args):
    termo = search_var.get().lower()
    for w in lista_frame.winfo_children():
        w.destroy()
    for nome, cmd in APPS:
        if termo in nome.lower():
            btn = tk.Button(lista_frame, text=nome, anchor="w", bg="#18181E", fg="#ECECEC", activebackground="#F4B8C8", activeforeground="#141418", relief="flat", font=("Sans", 10), padx=8, pady=6, cursor="hand2", command=lambda c=cmd: (subprocess.Popen(c), root.destroy()))
            btn.pack(fill="x", pady=2)

search_var.trace_add("write", filtrar)
filtrar()

footer = tk.Frame(root, bg="#18181E")
footer.pack(fill="x", padx=12, pady=10)
tk.Button(footer, text="Fechar", bg="#262630", fg="#CCCCCC", relief="flat", command=root.destroy).pack(side="left", expand=True, fill="x", padx=2)
tk.Button(footer, text="Sair", bg="#262630", fg="#F4B8C8", relief="flat", command=lambda: subprocess.Popen(["gret", "-f", "openbox"])).pack(side="left", expand=True, fill="x", padx=2)
tk.Button(footer, text="Desligar", bg="#262630", fg="#FF7A7A", relief="flat", command=lambda: subprocess.Popen(["systemctl", "poweroff"])).pack(side="left", expand=True, fill="x", padx=2)

root.bind("<Escape>", lambda e: root.destroy())
root.bind("<FocusOut>", lambda e: root.destroy() if root.focus_get() is None else None)
entry.focus_force()
root.mainloop()
