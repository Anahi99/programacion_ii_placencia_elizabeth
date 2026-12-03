from odoo import fields, models


class ResponsableCurso(models.Model):
    _name = 'equipo.prestamos.moto'
    _description = 'Responsable del curso'
    _order = 'name'

    name = fields.Char(string='Nombre completo', required=True)
    cedula = fields.Char(string='Cédula')
    correo = fields.Char(string='Correo electrónico')
    telefono = fields.Char(string='Teléfono')
    especialidad = fields.Char(string='Área o función')
