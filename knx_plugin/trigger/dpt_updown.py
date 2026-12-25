# SPDX-FileCopyrightText: 2021 Maja Massarini
# SPDX-License-Identifier: AGPL-3.0-only

from knx_plugin.trigger import Equal


class Up(Equal):

    DPT = {
        "type": "knx",
        "name": "DPT_UpDown",
        "addresses": [],
        "fields": {"direction": "up"},
    }


class Down(Equal):

    DPT = {
        "type": "knx",
        "name": "DPT_UpDown",
        "addresses": [],
        "fields": {"direction": "down"},
    }
