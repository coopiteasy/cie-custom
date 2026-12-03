# SPDX-FileCopyrightText: 2026 Coop IT Easy SC
#
# SPDX-License-Identifier: AGPL-3.0-or-later

from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    lst_price = fields.Float(
        "Pack Price",
        compute="_compute_product_lst_price",
        min_display_digits="Product Price",
        readonly=True,
    )

    @api.depends("product_variant_ids", "product_variant_ids.lst_price")
    def _compute_product_lst_price(self):
        unique_variants = self.filtered(lambda tmpl: tmpl.product_variant_count == 1)
        for template in unique_variants:
            template.lst_price = template.product_variant_ids[0].lst_price
        for template in self - unique_variants:
            template.lst_price = False

    # only works for single variants
    def copy(self, default=None):
        new_templates = super().copy(default)
        for template, new_template in zip(self, new_templates, strict=False):
            for line in template.product_variant_id.pack_line_ids:
                line.copy({"parent_product_id": new_template.product_variant_id.id})
        return new_templates
