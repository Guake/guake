# -*- coding: utf-8 -*-
# pylint: disable=redefined-outer-name

import uuid

import dbus
import pytest

from guake.main import main
from guake.main import rename_current_tab

TAB_UUID = str(uuid.uuid4())


@pytest.fixture
def remote(mocker):
    return mocker.Mock()


def test_rename_current_tab_renames_calling_tab(monkeypatch, remote):
    monkeypatch.setenv("GUAKE_TAB_UUID", TAB_UUID)
    rename_current_tab(remote, "title")
    remote.rename_tab_uuid.assert_called_once_with(TAB_UUID, "title")
    remote.rename_current_tab.assert_not_called()


def test_rename_current_tab_outside_guake(monkeypatch, remote):
    monkeypatch.delenv("GUAKE_TAB_UUID", raising=False)
    rename_current_tab(remote, "title")
    remote.rename_tab_uuid.assert_not_called()
    remote.rename_current_tab.assert_called_once_with("title")


@pytest.mark.parametrize("error", [dbus.DBusException, ValueError])
def test_rename_current_tab_unknown_calling_tab(monkeypatch, remote, error):
    monkeypatch.setenv("GUAKE_TAB_UUID", TAB_UUID)
    remote.rename_tab_uuid.side_effect = error
    rename_current_tab(remote, "title")
    remote.rename_current_tab.assert_called_once_with("title")


def test_rename_current_tab_after_selecting_another_tab(monkeypatch, remote):
    monkeypatch.setenv("GUAKE_TAB_UUID", TAB_UUID)
    rename_current_tab(remote, "title", tab_selected=True)
    remote.rename_tab_uuid.assert_not_called()
    remote.rename_current_tab.assert_called_once_with("title")


@pytest.mark.parametrize(
    "args, renames_calling_tab",
    [
        ([], True),
        (["-n", "/tmp"], False),
        (["-s", "1"], False),
        (["-e", "true"], False),
    ],
)
def test_main_rename_current_tab(mocker, monkeypatch, remote, args, renames_calling_tab):
    monkeypatch.setenv("GUAKE_TAB_UUID", TAB_UUID)
    monkeypatch.setattr("sys.argv", ["guake", *args, "-r", "title"])
    mocker.patch("dbus.SessionBus").return_value.get_object.return_value = remote
    remote.get_tab_count.return_value = 2

    main()

    assert remote.rename_tab_uuid.called == renames_calling_tab
    assert remote.rename_current_tab.called != renames_calling_tab
