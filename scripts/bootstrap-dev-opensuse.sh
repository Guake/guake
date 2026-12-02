#!/bin/bash

RUN=0
MAKE=0
DEV=0
OPT=0
ARGC="$#"

while test $# -gt 0
do
    case "$1" in
        run)
          RUN=1
          ;;
        make)
          MAKE=1
          ;;
        dev)
          DEV=1
          ;;
        opt)
          OPT=1
          ;;
    esac
    shift
done

if [[ "$ARGC" == "0" ]]; then
          RUN=1;
          MAKE=1;
          DEV=1;
          OPT=0;
fi


if [[ $RUN == "1" ]]; then
    echo "Install packages needed for execution"
    sudo zypper install \
        typelib-1_0-Keybinder-3_0 \
        typelib-1_0-Notify-0_7 \
        typelib-1_0-Vte-2_91 \
        typelib-1_0-Wnck-3_0 \
        libkeybinder-3_0-0 \
        python3-cairo \
        python3-devel \
        python3-dbus-python \
        python3-gobject \
        python3-setuptools_scm \
        python3-pip \
        gobject-introspection-devel \
        cairo-devel \
        pkg-config
fi

if [[ $MAKE == "1" ]]; then
    echo "Install packages needed for making guake"
    sudo zypper install \
        gettext-runtime \
        gsettings-desktop-schemas \
        make \
        pandoc-cli
fi

if [[ $DEV == "1" ]]; then
    echo "Install needed development packages"
    sudo zypper install \
        aspell-fr \
        dconf-editor \
        glade \
        poedit \
        gnome-tweaks
fi

if [[ $OPT == "1" ]]; then
    echo "Install packages optional for execution"
    sudo zypper install \
        gtk3-metatheme-numix
fi
