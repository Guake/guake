# -*- coding: utf-8 -*-
# pylint: disable=redefined-outer-name

import gi
import pytest

gi.require_version("Gtk", "3.0")
from gi.repository import Gio
from gi.repository import Gtk

from guake.paths import SCHEMA_DIR
from guake.prefs import PrefsCallbacks
from guake.settings import get_window_ontop


@pytest.fixture
def general(monkeypatch):
    monkeypatch.setenv("XDG_SESSION_TYPE", "wayland")
    monkeypatch.setenv("XDG_CURRENT_DESKTOP", "ubuntu:GNOME")
    source = Gio.SettingsSchemaSource.new_from_directory(SCHEMA_DIR, None, False)
    schema = source.lookup("guake.general", False)
    return Gio.Settings.new_full(schema, Gio.memory_settings_backend_new(), None)


@pytest.mark.parametrize(
    "desktop, session, x11, expected",
    [
        ("GNOME", "wayland", True, False),
        ("GNOME", "wayland", False, True),
        ("KDE", "wayland", True, True),
        ("GNOME", "x11", True, True),
    ],
)
def test_window_ontop_default(general, monkeypatch, mocker, desktop, session, x11, expected):
    monkeypatch.setenv("XDG_CURRENT_DESKTOP", desktop)
    monkeypatch.setenv("XDG_SESSION_TYPE", session)
    mocker.patch("guake.settings.gdk_is_x11_display", return_value=x11)
    assert get_window_ontop(general) is expected
    assert general.get_user_value("window-ontop") is None


def test_window_ontop_preference(general, mocker):
    mocker.patch("guake.settings.gdk_is_x11_display", return_value=True)
    dialog = mocker.Mock()
    dialog.settings.general = general
    checkbox = Gtk.CheckButton()
    checkbox.set_active(True)
    checkbox.connect("toggled", PrefsCallbacks(dialog).on_window_ontop_toggled)

    # Loading the dialog must not save the session-specific default.
    checkbox.set_active(get_window_ontop(general))
    assert not checkbox.get_active()
    assert general.get_user_value("window-ontop") is None

    checkbox.set_active(True)
    assert get_window_ontop(general)
    checkbox.set_active(False)
    assert not general.get_user_value("window-ontop").get_boolean()
    general.reset("window-ontop")
    assert not get_window_ontop(general)


def test_window_ontop_locked(general, mocker):
    mocker.patch("guake.settings.gdk_is_x11_display", return_value=True)
    mocker.patch.object(general, "is_writable", return_value=False)
    assert get_window_ontop(general)
