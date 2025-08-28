from odoo import models, fields, api


class OdootuTorial(models.Model):
    # NAMA DATABASE. KALAU PAKAI TITIK, MAKA DI DB JADI UNDERSCORE. JANGAN SAMPAI SAMA NAMANYA DENGAN TABEL LAIN
    _name = "odoo.tutorial"
    _description = "Odoo Technical Tutorial"

    name = fields.Char(string="Name", index=True)
    total = fields.Integer(string="Total")
    description = fields.Text(string="Description")
    # MEMBUAT RELASI MANY TO ONE DENGAN TABEL LAIN
    user_id = fields.Many2one("res.users", "User")
    total_compute = fields.Float(
        compute="_value_pc", store=True, string="Total Compute", readonly=True
    )
    tags_ids = fields.Many2many(
        "res.partner.category",
        "odoo_tutorial_res_partner_category_rel",
        "odoo_tutorial_id",
        "partner_category_id",
        "Tags",
    )
    # TABEL BARU
    odoo_tutorial_line = fields.One2many(
        "odoo.tutorial.line", "odoo_tutorial_id", "Odoo Tutorial"
    )
    active = fields.Boolean(string="Active", default=True)
    company_id = fields.Many2one("res.company", "Company")

    # @api.depends("total")
    #     def _value_pc(self):
    #         for record in self:
    #             record.total_compute = float(record.value) / 100


class OdootuTorialLine(models.Model):
    _name = "odoo.tutorial.line"
    _description = "Odoo Technical Tutorial Line"
    odoo_tutorial_id = fields.Many2one(
        comodel_name="odoo.tutorial", string="Odoo Tutorial", ondelete="cascade"
    )


class OdooModelTransient(models.TransientModel):
    _name = "odoo.tutorial.transient"
    _description = "Odoo Model Transient"


class OdooModelTes(models.TransientModel):
    _name = "odoo.tutorial.tes"
    _description = "Odoo Model Transient"


class OdooModelTes2(models.TransientModel):
    _name = "odoo.tutorial.tes2"
    _description = "Odoo Model Transient"


class OdooModelAbstract(models.AbstractModel):
    _name = "odoo.tutorial.abstract"
    _description = "Odoo Tutorial Abstract"
