from odoo import fields, models


class Curso(models.Model):
    _name = 'equipo.prestamos.equipo'
    _description = 'Curso'
    _order = 'name'

    name = fields.Char(string='Nombre del curso', required=True)
    codigo = fields.Char(string='Código del curso')
    descripcion = fields.Text(string='Descripción')
    duracion = fields.Char(string='Duración')
    grado_id = fields.Many2one('equipo.marcas', string='Grado')
    instructor_id = fields.Many2one('equipo.prestamos.moto', string='Responsable del curso')
    participantes_ids = fields.Many2many(
        'equipo.prestamos.cliente',
        'curso_participante_rel',
        'curso_id',
        'participante_id',
        string='Participantes'
    )
