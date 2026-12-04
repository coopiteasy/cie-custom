# SPDX-FileCopyrightText: 2026 Coop IT Easy SC
#
# SPDX-License-Identifier: AGPL-3.0-or-later

from odoo import models
from odoo.tools import html2plaintext, html_sanitize


class FsmOrder(models.Model):
    _inherit = "fsm.order"

    def get_location_directions_html(self):
        self.ensure_one()
        directions_html = self.location_directions
        if directions_html and html2plaintext(directions_html).strip():
            return html_sanitize(self.location_directions)
        return False
