import os
from urllib.parse import unquote

from gi.repository import GObject, Nautilus


class GhosttyExtension(GObject.GObject, Nautilus.MenuProvider):
    def __init__(self):
        super().__init__()

    def _open_ghostty(self, menu, folder):
        uri = folder.get_uri()
        if uri.startswith("file://"):
            # Strip 'file://' prefix and decode special characters (like spaces)
            path = unquote(uri[7:])
            os.system(f"ghostty --working-directory='{path}' &")

    def get_background_items(self, *args):
        # When right-clicking empty space inside a folder
        folder = args[-1] if args else args[0]
        item = Nautilus.MenuItem(
            name="Ghostty::OpenBackground",
            label="Open in Ghostty",
            tip="Open Ghostty terminal in this folder",
        )
        item.connect("activate", self._open_ghostty, folder)
        return [item]

    def get_file_items(self, *args):
        # When right-clicking on an actual folder icon
        files = args[0]
        if len(files) != 1 or not files[0].is_directory():
            return []

        folder = files[0]
        item = Nautilus.MenuItem(
            name="Ghostty::OpenFolder",
            label="Open in Ghostty",
            tip="Open Ghostty terminal in this folder",
        )
        item.connect("activate", self._open_ghostty, folder)
        return [item]
