from odoo import fields, models


class Participante(models.Model):
    _name = 'equipo.prestamos.cliente'
    _description = 'Participante del curso'
    _order = 'name'

    name = fields.Char(string='Nombre completo', required=True)
    cedula = fields.Char(string='Cédula')
    correo = fields.Char(string='Correo electrónico')
    telefono = fields.Char(string='Teléfono')
    fecha_inscripcion = fields.Date(string='Fecha de inscripción', default=fields.Date.today)
    cursos_ids = fields.Many2many(
        'equipo.prestamos.equipo',
        'curso_participante_rel',
        'participante_id',
        'curso_id',
        string='Cursos inscritos'
    )
