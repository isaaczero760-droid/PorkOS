#!/usr/bin/env python3
import gi, os
gi.require_version("Gtk", "3.0")
gi.require_version("Vte", "2.91")
from gi.repository import Gtk, Vte, GLib, Gdk

class PorkTerm(Gtk.Window):
    def __init__(self):
        super().__init__(title="🐷 PorkTerm")
        self.set_default_size(820, 480)

        # Estilo minimalista escuro com detalhe rosa-porco suave (#F472B6)
        css = Gtk.CssProvider()
        css.load_from_data(b"""
            window { background-color: #111115; }
        """)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        self.term = Vte.Terminal()
        self.term.set_scrollback_lines(5000)

        # Paleta minimalista Pork OS
        bg = Gdk.RGBA(); bg.parse("#111115")
        fg = Gdk.RGBA(); fg.parse("#E4E4E7")
        cursor = Gdk.RGBA(); cursor.parse("#F472B6")
        self.term.set_color_background(bg)
        self.term.set_color_foreground(fg)
        self.term.set_color_cursor(cursor)

        # Inicia o shell com banner discreto do Pork OS
        self.term.spawn_async(
            Vte.PtyFlags.DEFAULT,
            os.path.expanduser("~"),
            ["/bin/bash", "-c", "echo -e '\\e[38;5;211m  (oo)  PorkTerm v1.0 — Pork OS Environment\\e[0m\\n'; exec bash"],
            [],
            GLib.SpawnFlags.DEFAULT,
            None, None, -1, None, None
        )

        self.term.connect("child-exited", lambda *a: Gtk.main_quit())
        self.connect("key-press-event", self.on_key)
        self.add(self.term)
        self.show_all()

    def on_key(self, widget, event):
        ctrl_shift = (event.state & Gdk.ModifierType.CONTROL_MASK) and (event.state & Gdk.ModifierType.SHIFT_MASK)
        if ctrl_shift and event.keyval == Gdk.KEY_C:
            self.term.copy_clipboard_format(Vte.Format.TEXT)
            return True
        if ctrl_shift and event.keyval == Gdk.KEY_V:
            self.term.paste_clipboard()
            return True
        return False

if __name__ == "__main__":
    win = PorkTerm()
    win.connect("destroy", Gtk.main_quit)
    Gtk.main()
