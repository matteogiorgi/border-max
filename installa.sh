#!/bin/sh
# Installa i temi Bordo/Bordo-Max e il demone bordo-max. Si puo' lanciare da qualsiasi cartella.
set -e
dir=$(cd "$(dirname "$0")" && pwd)
[ -d "$dir/themes/Bordo" ] || { echo "temi non trovati in $dir/themes" >&2; exit 1; }

pkill -f "$HOME/.local/bin/bordo-max" 2>/dev/null || true   # ferma le vecchie istanze
sleep 1
mkdir -p "$HOME/.themes" "$HOME/.local/bin" "$HOME/.config/autostart"
rm -rf "$HOME/.themes/Bordo" "$HOME/.themes/Bordo-Max"
cp -r "$dir/themes/Bordo" "$dir/themes/Bordo-Max" "$HOME/.themes/"
install -m 755 "$dir/bordo-max" "$HOME/.local/bin/bordo-max"
cp "$dir/bordo-max.desktop" "$HOME/.config/autostart/"

xfconf-query -c xfwm4 -p /general/borderless_maximize -s false
xfconf-query -c xfwm4 -p /general/theme -s Bordo
nohup "$HOME/.local/bin/bordo-max" >/dev/null 2>&1 &
echo "fatto: temi in ~/.themes, bordo-max avviato"
