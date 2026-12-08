from odoo import fields, models


class AnoElectivo(models.Model):
    _name = 'equipo.prestamos.ano.electivo'
    _description = 'Año electivo'
    _order = 'fecha_inicio desc, name'

    name = fields.Char(string='Periodo', required=True)
    fecha_inicio = fields.Date(string='Fecha de inicio', required=True)
    fecha_fin = fields.Date(string='Fecha de finalización', required=True)
    activo = fields.Boolean(string='Activo', default=True)
    observaciones = fields.Text(string='Observaciones')

