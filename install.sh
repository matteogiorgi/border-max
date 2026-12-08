#!/bin/sh
# Install the Border/Border-Max themes and the border-max daemon. Can be run from any directory.
set -e
dir=$(cd "$(dirname "$0")" && pwd)
[ -d "$dir/themes/Border" ] || {
    echo "themes not found in $dir/themes" >&2
    exit 1
}

pkill -f "$HOME/.local/bin/border-max" 2>/dev/null || true # stop old instances
sleep 1
mkdir -p "$HOME/.themes" "$HOME/.local/bin" "$HOME/.config/autostart"
rm -rf "$HOME/.themes/Border" "$HOME/.themes/Border-Max"
cp -r "$dir/themes/Border" "$dir/themes/Border-Max" "$HOME/.themes/"
install -m 755 "$dir/border-max" "$HOME/.local/bin/border-max"
cp "$dir/border-max.desktop" "$HOME/.config/autostart/"

xfconf-query -c xfwm4 -p /general/borderless_maximize -s false
xfconf-query -c xfwm4 -p /general/theme -s Border
nohup "$HOME/.local/bin/border-max" >/dev/null 2>&1 &
echo "done: themes in ~/.themes, border-max started"
