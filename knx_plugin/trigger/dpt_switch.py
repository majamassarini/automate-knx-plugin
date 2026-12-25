# SPDX-FileCopyrightText: 2021 Maja Massarini
# SPDX-License-Identifier: AGPL-3.0-only

from knx_plugin.trigger import Equal


class On(Equal):

    DPT = {
        "type": "knx",
        "name": "DPT_Switch",
        "addresses": [],
        "fields": {"action": "on"},
    }


class Off(Equal):

    DPT = {
        "type": "knx",
        "name": "DPT_Switch",
        "addresses": [],
        "fields": {"action": "off"},
    }
