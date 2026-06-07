# Ghostty Nautilus Extension

A lightweight, native Python extension for the GNOME Files (Nautilus) manager that adds a clean, single "Open in Ghostty" context menu option. This eliminates the need for stock GNOME terminal packages (`gnome-console`, `ptyxis`, `gnome-terminal`) and cleanly maps right-clicks directly to Ghostty.

## Features

- **Pure Standalone Extension:** Works without installing heavy system-default terminal layouts.
- **Context Aware:** Works when right-clicking an empty space inside a folder or when right-clicking a directory icon.
- **URI-Safe:** Decodes path spacing and special characters properly.

## Prerequisites

Your Linux distribution needs the Nautilus Python binding engine installed.

**Fedora / RHEL:**

```bash
sudo dnf install -y nautilus-python
```

**Ubuntu / Debian:**

```bash
sudo apt install -y python3-nautilus
```

## Installation

1. Clone this repository to your local machine:

```bash
git clone https://github.com/sashauly/ghostty-nautilus-extension.git
cd ghostty-nautilus-extension
```

1. Create the local Nautilus extensions directory if it doesn't already exist:

```bash
mkdir -p ~/.local/share/nautilus-python/extensions
```

1. Copy the script into your user extension profile space:

```bash
cp ghostty-extension.py ~/.local/share/nautilus-python/extensions/
```

1. Completely restart Nautilus to drop its active memory cache and load the new script:

```bash
nautilus -q
killall -9 nautilus 2>/dev/null
```

## Troubleshooting Duplicates

If "Open in Ghostty" appears twice in your right-click menu, it means Ghostty's packaged system extension is running at the same time. You can remove the system-wide file override using:

```bash
sudo rm -f /usr/share/nautilus-python/extensions/com.mitchellh.ghostty.py
nautilus -q

```

## License

MIT
