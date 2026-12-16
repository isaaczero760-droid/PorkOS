#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk, messagebox
import subprocess, threading

DESTAQUES = {
    "Jogos & Emuladores": [
        ("Heroic Games Launcher", "com.heroicgameslauncher.hgl", "Jogos da Epic Games, GOG e Amazon"),
        ("RetroArch", "org.libretro.RetroArch", "Emulador multi-consoles retrô"),
        ("PCSX2", "net.pcsx2.PCSX2", "Emulador de PlayStation 2"),
        ("PPSSPP", "org.ppsspp.PPSSPP", "Emulador de PSP portátil"),
        ("AssaultCube", "net.cubers.AssaultCube", "FPS leve e rápido"),
    ],
    "Internet & Mídia": [
        ("Firefox", "org.mozilla.firefox", "Navegador web rápido e privado"),
        ("Discord", "com.discordapp.Discord", "Chat de voz e comunidades"),
        ("VLC Media Player", "org.videolan.VLC", "Reprodutor universal de vídeo e áudio"),
        ("OBS Studio", "com.obsproject.Studio", "Gravação e transmissão de tela"),
    ],
    "Ferramentas": [
        ("Flatseal", "com.github.tchx84.Flatseal", "Gerenciador de permissões Flatpak"),
        ("GIMP", "org.gimp.GIMP", "Editor de imagens completo"),
        ("qBittorrent", "org.qbittorrent.qBittorrent", "Cliente leve de downloads"),
    ]
}

class PorkBazaar(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🐽 Pork Bazaar — Loja de Aplicativos")
        self.geometry("760x520")
        self.configure(bg="#141418")

        # Topo: Título + Busca
        topo = tk.Frame(self, bg="#1A1A20", height=56)
        topo.pack(fill="x")
        tk.Label(topo, text="🐽 Pork Bazaar", font=("Sans", 14, "bold"), fg="#F4B8C8", bg="#1A1A20").pack(side="left", padx=16, pady=12)

        self.var_busca = tk.StringVar()
        ent = tk.Entry(topo, textvariable=self.var_busca, bg="#25252E", fg="#FFFFFF", insertbackground="#FFFFFF", relief="flat", font=("Sans", 10), width=26)
        ent.pack(side="right", padx=(6, 16), pady=14, ipady=4)
        ent.bind("<Return>", lambda e: self.buscar_flathub())
        tk.Button(topo, text="Buscar", command=self.buscar_flathub, bg="#F4B8C8", fg="#141418", relief="flat", font=("Sans", 9, "bold"), padx=10).pack(side="right", pady=14)

        # Barra de Categorias
        cats = tk.Frame(self, bg="#141418")
        cats.pack(fill="x", padx=16, pady=(10, 6))
        for cat in list(DESTAQUES.keys()) + ["Instalados"]:
            b = tk.Button(cats, text=cat, command=lambda c=cat: self.carregar_categoria(c), bg="#22222A", fg="#E0E0E0", activebackground="#F4B8C8", activeforeground="#141418", relief="flat", padx=12, pady=5, font=("Sans", 9, "bold"))
            b.pack(side="left", padx=(0, 8))

        # Área rolável de cartões
        container = tk.Frame(self, bg="#141418")
        container.pack(fill="both", expand=True, padx=16, pady=6)
        self.canvas = tk.Canvas(container, bg="#141418", highlightthickness=0)
        scroll = ttk.Scrollbar(container, orient="vertical", command=self.canvas.yview)
        self.frame_cards = tk.Frame(self.canvas, bg="#141418")
        self.frame_cards.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.create_window((0, 0), window=self.frame_cards, anchor="nw", width=705)
        self.canvas.configure(yscrollcommand=scroll.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        # Barra de status inferior
        self.status = tk.Label(self, text="Pronto — Selecione um app individualmente para instalar.", font=("Sans", 9), fg="#A0A0A8", bg="#1A1A20", anchor="w", padx=16, pady=6)
        self.status.pack(fill="x")

        self.carregar_categoria("Jogos & Emuladores")

    def limpar_cards(self):
        for w in self.frame_cards.winfo_children():
            w.destroy()

    def adicionar_card(self, nome, app_id, desc, instalado=False):
        card = tk.Frame(self.frame_cards, bg="#1C1C23", pady=10, padx=14)
        card.pack(fill="x", pady=5)

        info = tk.Frame(card, bg="#1C1C23")
        info.pack(side="left", fill="x", expand=True)
        tk.Label(info, text=nome, font=("Sans", 11, "bold"), fg="#FFFFFF", bg="#1C1C23", anchor="w").pack(fill="x")
        tk.Label(info, text=f"{desc}  •  [{app_id}]", font=("Sans", 8), fg="#9E9EA8", bg="#1C1C23", anchor="w").pack(fill="x")

        if instalado:
            tk.Button(card, text="Remover", command=lambda: self.executar_flatpak("uninstall", app_id, nome), bg="#3A2228", fg="#F4B8C8", relief="flat", padx=12, pady=4, font=("Sans", 9, "bold")).pack(side="right")
        else:
            tk.Button(card, text="Instalar", command=lambda: self.executar_flatpak("install", app_id, nome), bg="#F4B8C8", fg="#141418", relief="flat", padx=14, pady=4, font=("Sans", 9, "bold")).pack(side="right")

    def carregar_categoria(self, cat):
        self.limpar_cards()
        if cat == "Instalados":
            self.status.config(text="Listando aplicativos Flatpak instalados...")
            try:
                out = subprocess.check_output(["flatpak", "list", "--app", "--columns=name,application,description"], text=True).splitlines()
                for linha in out:
                    p = linha.split("\t")
                    if len(p) >= 2:
                        self.adicionar_card(p[0], p[1], p[2] if len(p) > 2 else "Aplicativo instalado", instalado=True)
                self.status.config(text=f"{len(out)} aplicativos instalados encontrados.")
            except Exception:
                self.status.config(text="Flatpak não disponível neste sistema.")
        else:
            for nome, app_id, desc in DESTAQUES.get(cat, []):
                self.adicionar_card(nome, app_id, desc, instalado=False)
            self.status.config(text=f"Categoria: {cat}")

    def buscar_flathub(self):
        termo = self.var_busca.get().strip()
        if not termo:
            return
        self.limpar_cards()
        self.status.config(text=f"Buscando '{termo}' no Flathub...")
        self.update()
        try:
            out = subprocess.check_output(["flatpak", "search", "--columns=name,application,description", termo], text=True, stderr=subprocess.DEVNULL).splitlines()
            resultados = [l.split("\t") for l in out if l.strip()][:15]
            for item in resultados:
                if len(item) >= 2:
                    self.adicionar_card(item[0], item[1], item[2] if len(item) > 2 else "Pacote Flathub", instalado=False)
            self.status.config(text=f"{len(resultados)} resultados exibidos para '{termo}'.")
        except Exception:
            self.status.config(text="Nenhum resultado encontrado ou Flatpak ausente.")

    def executar_flatpak(self, acao, app_id, nome):
        verb = "Instalar" if acao == "install" else "Remover"
        if not messagebox.askyesno("Confirmar", f"Deseja {verb.lower()} APENAS '{nome}' ({app_id})?"):
            return
        self.status.config(text=f"{verb}ndo {nome} em segundo plano... Aguarde.")
        def tarefa():
            cmd = ["flatpak", acao, "-y"] + (["flathub"] if acao == "install" else []) + [app_id]
            res = subprocess.run(cmd)
            msg = f"Sucesso ao {verb.lower()} {nome}!" if res.returncode == 0 else f"Falha ao {verb.lower()} {nome}."
            self.after(0, lambda: self.status.config(text=msg))
        threading.Thread(target=tarefa, daemon=True).start()

if __name__ == "__main__":
    PorkBazaar().mainloop()
