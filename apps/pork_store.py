#!/usr/bin/env python3
import subprocess
import os

def limpar():
    os.system("clear")

def buscar_e_instalar():
    while True:
        limpar()
        print("==================================================")
        print("            CODEBOX OS - FLATHUB STORE            ")
        print("==================================================")
        termo = input("\nDigite o nome do app/jogo (ou ENTER para sair): ").strip()
        if not termo:
            break

        print(f"\nBuscando '{termo}' no Flathub...\n")
        try:
            res = subprocess.check_output(
                ["flatpak", "search", "--columns=name,application,description", termo],
                text=True,
                stderr=subprocess.DEVNULL
            ).strip()
        except FileNotFoundError:
            print("Erro: 'flatpak' nao esta instalado neste sistema.")
            input("\nPressione ENTER para voltar...")
            break
        except Exception:
            res = ""

        if not res or "No matches found" in res:
            print("Nenhum aplicativo encontrado com esse nome.")
            input("\nPressione ENTER para tentar novamente...")
            continue

        linhas = [l.split("\t") for l in res.splitlines() if "\t" in l][:15]
        for idx, item in enumerate(linhas, start=1):
            nome = item[0].strip()
            app_id = item[1].strip() if len(item) > 1 else ""
            desc = item[2].strip()[:55] if len(item) > 2 else ""
            print(f" [{idx:2d}] {nome} ({app_id})")
            if desc:
                print(f"      {desc}")

        print("\n [ 0] Nova busca / Voltar")
        escolha = input("\nEscolha o NUMERO do app para instalar: ").strip()

        if not escolha.isdigit() or int(escolha) == 0:
            continue

        num = int(escolha)
        if 1 <= num <= len(linhas):
            nome_sel = linhas[num - 1][0].strip()
            id_sel = linhas[num - 1][1].strip()
            confirma = input(f"\nDeseja instalar APENAS '{nome_sel}' ({id_sel})? [s/N]: ").strip().lower()
            if confirma == "s":
                print(f"\nInstalando {nome_sel}...\n")
                subprocess.run(["flatpak", "install", "flathub", id_sel, "-y"])
                input("\nProcesso finalizado! Pressione ENTER para continuar...")

if __name__ == "__main__":
    buscar_e_instalar()
