# SPDX-FileCopyrightText: 2026 Coop IT Easy SC
#
# SPDX-License-Identifier: AGPL-3.0-or-later

{
    "name": "Accompagner Custom FSM Order Report",
    "summary": "Add two custom reports to FSM orders and hide the default one",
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
        "report/fsm_order_report_accompagner_base.xml",
        "report/fsm_order_report_partner.xml",
        "report/fsm_order_report_volunteer.xml",
        "views/fsm_order.xml",
    ],
}
