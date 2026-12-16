# -*- coding: utf-8 -*-
Curso = env['sacramentos.curso']
Inscripcion = env['sacramentos.inscripcion']

CURSOS = [
    {'clave': 'BAU1', 'name': 'Preparación para el Bautismo', 'sacramento': 'bautismo',
     'catequista': 'Catequista Rosa Játiva', 'fecha_inicio': '2027-01-10',
     'cupo': 12, 'costo': 10.0, 'estado': 'abierto'},
    {'clave': 'COM1', 'name': 'Primera Comunión - Grupo A', 'sacramento': 'comunion',
     'catequista': 'Sor María Elena Torres', 'fecha_inicio': '2026-10-05',
     'cupo': 25, 'costo': 20.0, 'estado': 'en_curso'},
    {'clave': 'COM2', 'name': 'Primera Comunión - Grupo B', 'sacramento': 'comunion',
     'catequista': 'Catequista Carlos Andrade', 'fecha_inicio': '2026-10-07',
     'cupo': 25, 'costo': 20.0, 'estado': 'en_curso'},
    {'clave': 'CON1', 'name': 'Confirmación Juvenil', 'sacramento': 'confirmacion',
     'catequista': 'Padre Jorge Villacís', 'fecha_inicio': '2026-08-15',
     'cupo': 30, 'costo': 30.0, 'estado': 'finalizado'},
    {'clave': 'CON2', 'name': 'Confirmación de Adultos', 'sacramento': 'confirmacion',
     'catequista': 'Catequista Marcos Paredes', 'fecha_inicio': '2027-02-01',
     'cupo': 20, 'costo': 35.0, 'estado': 'abierto'},
    {'clave': 'MAT1', 'name': 'Curso Prematrimonial', 'sacramento': 'matrimonio',
     'catequista': 'Padre Antonio Salazar', 'fecha_inicio': '2026-09-12',
     'cupo': 15, 'costo': 40.0, 'estado': 'finalizado'},
]

INSCRIPCIONES = [
    ('COM1', 'Elizabeth Placencia', '1700000001', '2026-09-20', 'aprobado', 20.0, 9.0, 10),
    ('COM1', 'Mateo Guerrero', '1700000002', '2026-09-21', 'aprobado', 20.0, 8.5, 9),
    ('COM1', 'Camila Proaño', '1700000003', '2026-09-22', 'pendiente', 10.0, 0.0, 4),
    ('COM1', 'Santiago Loor', '1700000004', '2026-09-23', 'aprobado', 20.0, 9.5, 10),
    ('COM1', 'Emilia Rosero', '1700000005', '2026-09-25', 'retirado', 5.0, 0.0, 2),
    ('COM2', 'Daniel Almeida', '1700000006', '2026-09-24', 'aprobado', 20.0, 8.0, 8),
    ('COM2', 'Sofía Benavides', '1700000007', '2026-09-24', 'aprobado', 20.0, 9.2, 10),
    ('COM2', 'Joaquín Narváez', '1700000008', '2026-09-26', 'pendiente', 0.0, 0.0, 0),
    ('COM2', 'Isabella Cruz', '1700000009', '2026-09-27', 'aprobado', 15.0, 7.5, 7),
    ('CON1', 'Andrés Mejía', '1700000010', '2026-07-30', 'aprobado', 30.0, 9.0, 12),
    ('CON1', 'Paola Zambrano', '1700000011', '2026-07-31', 'aprobado', 30.0, 8.8, 11),
    ('CON1', 'Kevin Ortiz', '1700000012', '2026-08-01', 'retirado', 15.0, 0.0, 5),
    ('CON1', 'Lucía Vera', '1700000013', '2026-08-02', 'aprobado', 30.0, 9.6, 12),
    ('CON2', 'Gabriela Núñez', '1700000014', '2026-12-01', 'pendiente', 17.5, 0.0, 0),
    ('CON2', 'Fernando Quishpe', '1700000015', '2026-12-03', 'pendiente', 35.0, 0.0, 0),
    ('MAT1', 'Diego Salgado', '1700000016', '2026-08-20', 'aprobado', 40.0, 9.0, 6),
    ('MAT1', 'Andrea Tapia', '1700000017', '2026-08-20', 'aprobado', 40.0, 9.0, 6),
    ('MAT1', 'Jorge Yánez', '1700000018', '2026-08-25', 'aprobado', 40.0, 8.0, 5),
    ('MAT1', 'Carolina Mora', '1700000019', '2026-08-25', 'aprobado', 40.0, 8.5, 6),
    ('BAU1', 'Patricio León', '1700000020', '2026-12-05', 'pendiente', 10.0, 0.0, 0),
    ('BAU1', 'Elena Bravo', '1700000021', '2026-12-06', 'pendiente', 5.0, 0.0, 0),
    ('BAU1', 'Ricardo Maldonado', '1700000022', '2026-12-07', 'pendiente', 0.0, 0.0, 0),
]

cursos_por_clave = {}
cursos_creados = 0

for datos in CURSOS:
    valores = dict(datos)
    clave = valores.pop('clave')
    curso = Curso.search([('name', '=', valores['name'])], limit=1)
    if not curso:
        curso = Curso.create(valores)
        cursos_creados += 1
        print(f"Curso creado: {curso.name}")
    else:
        print(f"Curso ya existe: {curso.name}")
    cursos_por_clave[clave] = curso

insc_creadas = 0

for (clave, participante, cedula, fecha, estado, monto, nota, asistencias) in INSCRIPCIONES:
    curso = cursos_por_clave[clave]
    existente = Inscripcion.search([
        ('cedula', '=', cedula),
        ('curso_id', '=', curso.id),
    ], limit=1)
    if not existente:
        Inscripcion.create({
            'participante': participante,
            'cedula': cedula,
            'curso_id': curso.id,
            'fecha_inscripcion': fecha,
            'estado': estado,
            'monto_pagado': monto,
            'nota': nota,
            'asistencias': asistencias,
        })
        insc_creadas += 1
        print(f"Inscripción creada: {participante} -> {curso.name}")
    else:
        print(f"Inscripción ya existe: {participante} -> {curso.name}")

env.cr.commit()

print(f"\n{cursos_creados} cursos nuevos, {insc_creadas} inscripciones nuevas.")
print("Total cursos:", Curso.search_count([]))
print("Total inscripciones:", Inscripcion.search_count([]))