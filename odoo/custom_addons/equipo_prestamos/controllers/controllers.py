# from odoo import http


# class EquiposPrestamos(http.Controller):
#     @http.route('/equipos_prestamos/equipos_prestamos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/equipos_prestamos/equipos_prestamos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('equipos_prestamos.listing', {
#             'root': '/equipos_prestamos/equipos_prestamos',
#             'objects': http.request.env['equipos_prestamos.equipos_prestamos'].search([]),
#         })

#     @http.route('/equipos_prestamos/equipos_prestamos/objects/<model("equipos_prestamos.equipos_prestamos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('equipos_prestamos.object', {
#             'object': obj
#         })

