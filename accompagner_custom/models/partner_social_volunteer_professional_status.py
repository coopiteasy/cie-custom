# SPDX-FileCopyrightText: 2026 Coop IT Easy SC
#
# SPDX-License-Identifier: AGPL-3.0-or-later

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class PartnerSocialVolunteerProfessionalStatus(models.Model):
    _name = "partner.social.volunteer.professional.status"
    _description = "Social Volunteer Professional Status"
    _order = "name"

    name = fields.Char(required=True, translate=True)
    active = fields.Boolean(default=True)

    @api.constrains("name")
    def _check_name_unique(self):
        for rec in self:
            if self.search_count([("name", "=", rec.name), ("id", "!=", rec.id)]):
                raise ValidationError(_("Name already exists!"))
