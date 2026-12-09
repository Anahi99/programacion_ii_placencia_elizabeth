from odoo import fields, models

class Etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'Etiqueta'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de etiqueta')
    descripcion = fields.Text(string='Descripción')