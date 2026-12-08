# border-max

Minimal xfwm4 themes for XFCE, plus a small daemon that changes the window border color when the active window is maximized.

- **Border**: flat 4 px border, blue (`#3B7DDD`) when active, grey when inactive. No title bar text, no buttons.
- **Border-Max**: the same theme in orange (`#E07A1F`).
- **border-max**: a POSIX `sh` script that switches to Border-Max while the active window is maximized and back to Border otherwise.

<img class="shot-img" src="scrot.png" alt="Border-Max screenshot" />




## Requirements

- XFCE with xfwm4
- `xprop` and `xfconf-query`
- Python 3, only to regenerate the themes




## Install

```sh
./install.sh
```

The installer:

- copies the themes to `~/.themes/`
- installs the script as `~/.local/bin/border-max`
- adds `border-max.desktop` to `~/.config/autostart/`
- turns off `borderless_maximize`, so maximized windows keep their border
- selects the Border theme and starts the daemon

It stops any running instance first, so you can run it again after changing something.




## Usage

The daemon starts automatically at login. To run it by hand, with other themes if you like:

```sh
border-max [NORMAL_THEME [MAXIMIZED_THEME]]   # defaults: Border Border-Max
```

Only one instance runs at a time: starting a new one replaces the old one. On exit it sets the normal theme again.

Each theme change goes to `$XDG_RUNTIME_DIR/border-max.log`, with the active window and its `_NET_WM_STATE`:

```
21:55:12 start (pid 50470)
21:55:12 active=0x5000002 state=[_NET_WM_STATE_MAXIMIZED_HORZ, _NET_WM_STATE_MAXIMIZED_VERT, _NET_WM_STATE_FOCUSED] Border -> Border-Max
```




## How it works

Two `xprop -spy` processes write into a FIFO:

- one watches `_NET_ACTIVE_WINDOW` on the root window
- one watches `_NET_WM_STATE` on the current active window, and is replaced whenever the active window changes

The script does not trust what these events say. Each event only wakes it up. It then reads the active window and its state again, and sets the theme only if it differs from the one `xfconf-query` reports. A late event from a window that is no longer active can't force the wrong theme.

Watchers are stopped with `SIGKILL`. Under dash, a child just forked with `&` briefly inherits the parent's `TERM` trap. A `SIGTERM` that arrives before the `exec` is lost, and the old `xprop` keeps running. Orphan watchers on maximized windows used to leave the border orange on windows that weren't maximized.

To check that no watchers are leaking, this should always print two lines:

```sh
pgrep -af 'xprop -spy'
```




## Changing the colors

`make-theme.py` writes a theme into `NAME/xfwm4/` under the current directory:

```sh
cd themes
python3 ../make-theme.py Border     '#3B7DDD'
python3 ../make-theme.py Border-Max '#E07A1F'
```

The second argument is the active border color. The inactive colors, the border width (`W`) and the other values are at the top of the script. Run `./install.sh` again afterwards.




## Files

| File                                 | Purpose          |
|--------------------------------------|------------------|
| `border-max`                         | the daemon       |
| `border-max.desktop`                 | autostart entry  |
| `install.sh`                         | installer        |
| `make-theme.py`                      | theme generator  |
| `themes/Border`, `themes/Border-Max` | generated themes |
