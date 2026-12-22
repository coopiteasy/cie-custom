# SPDX-FileCopyrightText: 2026 Coop IT Easy SC
#
# SPDX-License-Identifier: AGPL-3.0-or-later

{
    "name": "Acompagner Custom Fieldservice",
    "summary": "Fieldservice customizations for Accompagner",
    "version": "18.0.1.0.0",
    "category": "Field Service",
    "website": "https://github.com/coopiteasy/cie-custom",
    "author": "Coop IT Easy SC",
    "maintainers": ["mihien"],
    "license": "AGPL-3",
    "depends": [
        "accompagner_custom",
        "fieldservice",
    ],
    "data": [
        "data/fsm_stage.xml",
        "views/fsm_order.xml",
    ],
}
