import curses, os, subprocess

BASE = os.path.expanduser("~/codebox_pro")
WIN_DIR = os.path.join(BASE, "windows_games")
PFX_DIR = os.path.join(BASE, "prefixes")

def rodar_exe(stdscr, arquivo):
    curses.endwin()
    nome_limpo = os.path.splitext(arquivo)[0].replace(" ", "_")
    prefixo = os.path.join(PFX_DIR, nome_limpo)
    os.makedirs(prefixo, exist_ok=True)
    env = os.environ.copy()
    env["WINEPREFIX"] = prefixo
    env["WINEDEBUG"] = "-all"
    caminho_exe = os.path.join(WIN_DIR, arquivo)
    print(f"\n>>> [CODEBOX PRO WINE ENGINE] Preparando prefixo isolado: {nome_limpo}...")
    print(f">>> Iniciando {arquivo}...\n")
    subprocess.run(["wine", caminho_exe], env=env)
    input("\nSessao encerrada. Pressione ENTER para voltar ao CodeBoxOS Pro...")
    stdscr.refresh()

def instalar_runtimes(stdscr):
    curses.endwin()
    prefixo = os.path.join(PFX_DIR, "default_gaming")
    os.makedirs(prefixo, exist_ok=True)
    env = os.environ.copy()
    env["WINEPREFIX"] = prefixo
    print("\n>>> Instalando bibliotecas essenciais de jogos Windows (d3dx9 + vcrun2019)...\n")
    subprocess.run(["winetricks", "-q", "d3dx9", "vcrun2019"], env=env)
    input("\nConcluido! Pressione ENTER para voltar...")
    stdscr.refresh()

def main(stdscr):
    curses.curs_set(0)
    sel = 0
    while True:
        exes = sorted([f for f in os.listdir(WIN_DIR) if f.lower().endswith((".exe", ".msi"))])
        itens = [f"[EXE] {f}" for f in exes] + [
            "[ + INSTALAR RUNTIMES WINDOWS (DIRECTX / VISUAL C++) ]",
            "[ VOLTAR AO CODEBOX OS PRO ]"
        ]
        stdscr.clear()
        stdscr.border()
        stdscr.addstr(1, 3, "CODEBOX PRO - MOTOR WINE NATIVO INTEGRADO", curses.A_BOLD)
        stdscr.addstr(3, 4, f"Pasta monitorada: ~/codebox_pro/windows_games/ ({len(exes)} .exe encontrados)")
        for i, it in enumerate(itens):
            if i == sel:
                stdscr.attron(curses.A_REVERSE)
                stdscr.addstr(5 + i, 5, f"> {it}")
                stdscr.attroff(curses.A_REVERSE)
            else:
                stdscr.addstr(5 + i, 5, f"  {it}")
        stdscr.addstr(16, 3, "[SETAS] Escolher   [ENTER] Executar com Wine Isolado   [ESC] Voltar")
        stdscr.refresh()
        k = stdscr.getch()
        if k == curses.KEY_UP and sel > 0: sel -= 1
        elif k == curses.KEY_DOWN and sel < len(itens) - 1: sel += 1
        elif k in (27, ord('q'), ord('Q')) or (k in (10, 13) and sel == len(itens) - 1): break
        elif k in (10, 13):
            if sel < len(exes): rodar_exe(stdscr, exes[sel])
            elif sel == len(exes): instalar_runtimes(stdscr)

curses.wrapper(main)
