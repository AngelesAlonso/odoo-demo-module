from odoo import models, fields

class MyModel(models.Model):
    _name = 'my.model'
    _description = 'Modelo de ejemplo'

    name = fields.Char(string="Nombre", required=True)
    description = fields.Text(string="Descripcion")
    active = fields.Boolean(string="Activo", default=true)