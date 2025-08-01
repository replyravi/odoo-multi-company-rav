# -*- coding: utf-8 -*-
from odoo import models, fields, api


class ResCompany(models.Model):
    _inherit = 'res.company'

    bigsf = fields.Binary(
        string="Company BigSF",
        help="This field holds the image used to display a BigSF for a given company."
    )

    @api.depends('bigsf')
    def _compute_bigsf_url(self):
        """Compute the BigSF URL for each company."""
        base_url = self.env['ir.config_parameter'].sudo().get_param('web.base.url')
        for company in self:
            if company.bigsf:
                company.bigsf_url = f"data:image/x-icon;base64,{company.bigsf.decode('utf-8')}"
            else:
                company.bigsf_url = f"{base_url}/web/static/img/favicon.ico"

    bigsf_url = fields.Char(
        string="BigSF URL",
        compute='_compute_bigsf_url',
        store=True,
        help="URL of the BigSF for this company."
    ) 