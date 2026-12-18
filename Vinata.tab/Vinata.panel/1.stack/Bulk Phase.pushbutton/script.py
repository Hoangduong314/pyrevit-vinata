# -*- coding: utf-8 -*-
"""Chay cong cu Bulk Phase cua extension WeBIM.

Nut nay la LOI TRO, khong nhan ban code: toan bo logic nam trong
WeBIM.tab/Model.panel/Modify.stack/Bulk Phase.pushbutton (repo pyrevit-webim).
Can cai va bat extension WeBIM thi nut moi chay duoc.
"""
__title__ = "Bulk Phase"
__doc__ = u"Ch\u1ea1y c\u00f4ng c\u1ee5 Bulk Phase c\u1ee7a extension WeBIM (l\u1eddi tr\u1ecf, m\u1ed9t ngu\u1ed3n code)."

from pyrevit import forms
from pyrevit.loader import sessionmgr

TARGET_NAME = "Bulk Phase"
TARGET_EXT_HINT = "webim"


def _norm(text):
    return "".join(ch if ch.isalnum() else "_" for ch in (text or "").lower())


def _looks_like_bulk_phase(cmd):
    try:
        name = (cmd.name or "").strip()
        uid = _norm(cmd.unique_id or cmd.typename)
    except Exception:
        return False
    if name == TARGET_NAME:
        return True
    return "bulk_phase" in uid or "bulkphase" in uid


def _find_target():
    try:
        commands = sessionmgr.find_all_commands(cache=False)
    except Exception:
        return None
    fallback = None
    for cmd in commands:
        if not _looks_like_bulk_phase(cmd):
            continue
        try:
            ext = (cmd.extension or "").lower()
        except Exception:
            ext = ""
        if TARGET_EXT_HINT in ext:
            return cmd
        if fallback is None:
            fallback = cmd
    return fallback


target = _find_target()
if target:
    sessionmgr.execute_command_cls(target.extcmd_type, exec_from_ui=True)
else:
    forms.alert(
        u"Kh\u00f4ng t\u00ecm th\u1ea5y c\u00f4ng c\u1ee5 'Bulk Phase'.\n"
        u"H\u00e3y c\u00e0i v\u00e0 b\u1eadt extension WeBIM "
        u"(https://github.com/Hoangduong314/pyrevit-webim.git) r\u1ed3i Reload pyRevit.",
        title=u"Vinata - Bulk Phase",
        exitscript=False,
    )
