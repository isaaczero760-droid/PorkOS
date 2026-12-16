#!/bin/bash
mkdir -p ~/.config/autostart ~/Desktop

# Aplica tema escuro minimalista e botões limpos no XFCE
xfconf-query -c xsettings -p /Net/ThemeName -s "Adwaita-dark" 2>/dev/null || true
xfconf-query -c xfwm4 -p /general/theme -s "Default-hdpi" 2>/dev/null || true
xfconf-query -c xfwm4 -p /general/use_compositing -s true 2>/dev/null || true

# Aplica o Wallpaper oficial do Pork OS
WALL="/opt/PorkOS/wallpapers/pork_mint.png"
[ ! -f "$WALL" ] && WALL="$HOME/PorkOS-Release/wallpapers/pork_mint.png"
for p in $(xfconf-query -c xfce4-desktop -l 2>/dev/null | grep last-image); do
    xfconf-query -c xfce4-desktop -p "$p" -s "$WALL"
done

# Cria atalhos na Area de Trabalho do XFCE
cp /usr/share/applications/pork-term.desktop ~/Desktop/ 2>/dev/null || true
cp /usr/share/applications/pork-store.desktop ~/Desktop/ 2>/dev/null || true
chmod +x ~/Desktop/*.desktop 2>/dev/null || true
