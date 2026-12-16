#!/bin/bash
set -e
INSTALL_DIR="\$HOME/PorkOS-Release"
SCRIPT_DIR="\$(cd "(dirname "{BASH_SOURCE[0]}")" && pwd)"
[ "\$SCRIPT_DIR" != "\(INSTALL_DIR" ] && mkdir -p "\)INSTALL_DIR" && cp -r "\(SCRIPT_DIR"/* "\)INSTALL_DIR/"

sudo apt update
sudo apt install -y xfce4-session xfwm4 xfdesktop4 xfce4-panel xfce4-settings thunar python3-tk python3-gi gir1.2-gtk-3.0 gir1.2-vte-2.91 python3-pil flatpak wmctrl feh pulseaudio-utils network-manager

chmod +x "\$INSTALL_DIR/bin/"* "\(INSTALL_DIR/apps/"*.py "\)INSTALL_DIR/scripts/"*.sh 2>/dev/null || true
sudo ln -sf "\$INSTALL_DIR/bin/pork-term" /usr/local/bin/pork-term
sudo ln -sf "\$INSTALL_DIR/bin/porkfetch" /usr/local/bin/porkfetch
sudo ln -sf "\$INSTALL_DIR/bin/pork-menu" /usr/local/bin/pork-menu

mkdir -p ~/.local/share/applications ~/Desktop
cp "\(INSTALL_DIR/apps/pork_bazaar.py" "\)INSTALL_DIR/apps/pork_store.py" 2>/dev/null || true

cat << 'DESKTOP' > ~/.local/share/applications/pork-term.desktop
[Desktop Entry]
Type=Application
Name=PorkTerm
Exec=pork-term
Icon=utilities-terminal
Categories=System;TerminalEmulator;
DESKTOP

cat << 'DESKTOP' > ~/.local/share/applications/pork-store.desktop
[Desktop Entry]
Type=Application
Name=Pork Store
Exec=python3 \$HOME/PorkOS-Release/apps/pork_bazaar.py
Icon=system-software-install
Categories=System;
DESKTOP

cp ~/.local/share/applications/pork-term.desktop ~/.local/share/applications/pork-store.desktop ~/Desktop/ 2>/dev/null || true
chmod +x ~/Desktop/*.desktop 2>/dev/null || true
"\$INSTALL_DIR/scripts/setup_pork_xfce.sh"
echo "=== PORK OS INSTALADO COM SUCESSO! ==="
