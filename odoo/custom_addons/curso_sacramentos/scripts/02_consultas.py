# -*- coding: utf-8 -*-
Curso = env['sacramentos.curso']
Inscripcion = env['sacramentos.inscripcion']


def titulo(texto):
    print("\n" + "=" * 70)
    print(texto)
    print("=" * 70)


titulo("Actividad 1: cursos creados con create()")
print("Cursos en la base:", Curso.search_count([]))
for c in Curso.search([]):
    print(f"  id={c.id} | {c.name}")

titulo("Actividad 2: inscripciones creadas y ligadas a su curso")
print("Inscripciones en la base:", Inscripcion.search_count([]))
for i in Inscripcion.search([], limit=8):
    print(f"  {i.participante} -> {i.curso_id.name}")

titulo("Actividad 3: search([]) en el primer modelo")
cursos = Curso.search([])
print(cursos)
print("Nombres:", cursos.mapped('name'))

titulo("Actividad 4: browse()")
id_conf = Curso.search([('name', '=', 'Confirmación Juvenil')], limit=1).id
curso_conf = Curso.browse(id_conf)
print(f"id={curso_conf.id} | {curso_conf.name} | {curso_conf.catequista} | costo={curso_conf.costo}")

titulo("Actividad 5: dominio con condiciones")
cursos_dom = Curso.search([('sacramento', '=', 'comunion'), ('costo', '>=', 20)])
for c in cursos_dom:
    print(f"  {c.name} | costo={c.costo}")

titulo("Actividad 6: write() en un registro")
curso_bau = Curso.search([('name', '=', 'Preparación para el Bautismo')], limit=1)
print("Antes  :", curso_bau.cupo, "|", curso_bau.catequista)
curso_bau.write({'cupo': 15, 'catequista': 'Catequista Elena Bravo'})
print("Después:", curso_bau.cupo, "|", curso_bau.catequista)

titulo("Actividad 7: search() + write() en varios registros")
abiertos = Curso.search([('estado', '=', 'abierto')])
print("Cursos abiertos:", abiertos.mapped('name'))
abiertos.write({'cupo': 40})
print("Cupos después:", abiertos.mapped('cupo'))

titulo("Actividad 8: unlink()")
temporal = Curso.create({'name': 'Curso temporal (para eliminar)', 'sacramento': 'bautismo'})
print("Existe antes de eliminar:", Curso.search_count([('name', '=', temporal.name)]))
temporal.unlink()
print("Existe después de eliminar:", Curso.search_count([('name', '=', 'Curso temporal (para eliminar)')]))

env.cr.rollback()
env.invalidate_all()
Curso = env['sacramentos.curso']
Inscripcion = env['sacramentos.inscripcion']

titulo("Actividad 9: inscripciones de un curso específico")
curso_com = Curso.search([('name', '=', 'Primera Comunión - Grupo A')], limit=1)
insc_curso = Inscripcion.search([('curso_id', '=', curso_com.id)])
for i in insc_curso:
    print(f"  {i.participante} | {i.estado}")

titulo("Actividad 10: curso.inscripcion_ids (One2many)")
print(curso_com.inscripcion_ids)
print("Participantes:", curso_com.inscripcion_ids.mapped('participante'))

titulo("Actividad 11: operadores lógicos")
dom_or = ['|', ('estado', '=', 'pendiente'), ('estado', '=', 'retirado')]
print("Pendientes o retirados:", Inscripcion.search_count(dom_or))

dom_not = ['!', ('estado', '=', 'retirado')]
print("No retirados:", Inscripcion.search_count(dom_not))

dom_comb = [
    '&',
        '|', ('estado', '=', 'aprobado'), ('estado', '=', 'pendiente'),
        '!', ('curso_id.sacramento', '=', 'matrimonio'),
]
for i in Inscripcion.search(dom_comb, limit=6):
    print(f"  {i.participante} | {i.estado} | {i.curso_id.name}")
print("Total con el dominio combinado:", Inscripcion.search_count(dom_comb))

titulo("Actividad 12: order y limit (5 mayores pagos)")
for i in Inscripcion.search([], order='monto_pagado desc, participante asc', limit=5):
    print(f"  {i.participante} | pagó {i.monto_pagado}")

titulo("Actividad 13: paginación")
tam_pagina = 5
print("Total de registros:", Inscripcion.search_count([]))
for pagina in range(1, 4):
    offset = (pagina - 1) * tam_pagina
    registros = Inscripcion.search([], order='id asc', limit=tam_pagina, offset=offset)
    print(f"\nPágina {pagina} (offset={offset}):")
    for r in registros:
        print(f"  {r.id} - {r.participante}")

titulo("Actividad 14: acceso a datos de la relación")
for i in Inscripcion.search([], limit=5):
    print(f"{i.participante} -> curso: {i.curso_id.name} | "
          f"sacramento: {i.curso_id.sacramento} | catequista: {i.curso_id.catequista}")

confirmandos = Inscripcion.search([('curso_id.sacramento', '=', 'confirmacion')])
print("\nInscritos en cursos de confirmación:", confirmandos.mapped('participante'))
print("Cursos distintos:", confirmandos.mapped('curso_id.name'))

titulo("Actividad 15: search_count()")
print("Total cursos:", Curso.search_count([]))
print("Total inscripciones:", Inscripcion.search_count([]))
print("Inscripciones aprobadas:", Inscripcion.search_count([('estado', '=', 'aprobado')]))

titulo("Actividad 16: _read_group con id:count")
por_estado = Inscripcion._read_group([], groupby=['estado'], aggregates=['id:count'])
print("Inscripciones por estado:")
for estado, total in por_estado:
    print(f"  {estado}: {total}")

por_curso = Inscripcion._read_group([], groupby=['curso_id'], aggregates=['id:count'])
print("\nInscripciones por curso:")
for curso, total in por_curso:
    print(f"  {curso.name}: {total}")

titulo("Actividad 17: sum")
res = Inscripcion._read_group([], aggregates=['monto_pagado:sum'])
print("Total recaudado en inscripciones:", res[0][0])

res = Curso._read_group([], aggregates=['costo:sum'])
print("Suma de los costos de los cursos:", res[0][0])

titulo("Actividad 18: avg")
res = Inscripcion._read_group([('estado', '=', 'aprobado')], aggregates=['nota:avg'])
print("Nota promedio de los aprobados:", round(res[0][0], 2))

titulo("Actividad 19: min y max")
nota_min, nota_max = Inscripcion._read_group(
    [('estado', '=', 'aprobado')], aggregates=['nota:min', 'nota:max'])[0]
print(f"Nota mínima: {nota_min} | Nota máxima: {nota_max}")

pago_min, pago_max = Inscripcion._read_group(
    [('monto_pagado', '>', 0)], aggregates=['monto_pagado:min', 'monto_pagado:max'])[0]
print(f"Pago mínimo: {pago_min} | Pago máximo: {pago_max}")

titulo("Actividad 20: agrupación + varias agregaciones por curso")
filas = Inscripcion._read_group(
    [('estado', '=', 'aprobado')],
    groupby=['curso_id'],
    aggregates=['id:count', 'monto_pagado:sum', 'nota:avg'],
)
filas = sorted(filas, key=lambda f: f[2], reverse=True)

print(f"{'Curso':35} {'Aprobados':>9} {'Recaudado':>10} {'Nota prom.':>10}")
for curso, aprobados, recaudado, nota_prom in filas:
    print(f"{curso.name:35} {aprobados:>9} {recaudado:>10.2f} {nota_prom:>10.2f}")

mejor = filas[0]
mejor_nota = max(filas, key=lambda f: f[3])
print(f"\nInterpretación: '{mejor[0].name}' es el curso que más dinero recaudó "
      f"({mejor[2]:.2f} USD) con {mejor[1]} aprobados, y '{mejor_nota[0].name}' "
      f"tiene el mejor promedio de notas ({mejor_nota[3]:.2f}).")