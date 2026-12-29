# -*- coding: utf-8 -*-
# pylint: disable=redefined-outer-name
import os

import pytest

from guake.utils import FileManager
from guake.utils import get_mouse_monitor
from guake.utils import get_process_name


def test_file_manager(fs):
    fs.create_file("/foo/bar", contents="test")
    fm = FileManager()
    assert fm.read("/foo/bar") == "test"


def test_file_manager_hit(fs):
    f = fs.create_file("/foo/bar", contents="test")

    fm = FileManager(delta=9999)
    assert fm.read("/foo/bar") == "test"
    f.set_contents("changed")
    assert fm.read("/foo/bar") == "test"


def test_file_manager_miss(fs):
    f = fs.create_file("/foo/bar", contents="test")

    fm = FileManager(delta=0.0)
    assert fm.read("/foo/bar") == "test"
    f.set_contents("changed")
    assert fm.read("/foo/bar") == "changed"


def test_file_manager_clear(fs):
    f = fs.create_file("/foo/bar", contents="test")

    fm = FileManager(delta=9999)
    assert fm.read("/foo/bar") == "test"
    f.set_contents("changed")
    assert fm.read("/foo/bar") == "test"
    fm.clear()
    assert fm.read("/foo/bar") == "changed"


def test_process_name():
    assert get_process_name(os.getpid())


@pytest.mark.parametrize(
    "wayland, is_x11, n_monitors, placed, expected",
    [
        (True, True, 2, "placed", "placed"),
        (True, True, 2, None, "pointer"),  # the window manager did not answer
        (True, True, 1, "placed", "pointer"),
        (True, False, 2, "placed", "pointer"),
        (False, True, 2, "placed", "pointer"),
    ],
)
def test_get_mouse_monitor(mocker, monkeypatch, wayland, is_x11, n_monitors, placed, expected):
    if wayland:
        monkeypatch.setenv("WAYLAND_DISPLAY", "wayland-0")
    else:
        monkeypatch.delenv("WAYLAND_DISPLAY", raising=False)
    mocker.patch("guake.utils.gdk_is_x11_display", return_value=is_x11)
    mocker.patch("guake.utils.get_monitor_from_placement", return_value=placed)
    display = mocker.Mock()
    display.get_n_monitors.return_value = n_monitors
    display.get_default_seat().get_pointer().get_position.return_value = (None, 10, 20)
    display.get_monitor_at_point.return_value = "pointer"

    assert get_mouse_monitor(display) == expected
