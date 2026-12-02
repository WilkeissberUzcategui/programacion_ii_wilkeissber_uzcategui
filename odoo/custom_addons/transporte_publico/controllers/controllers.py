# from odoo import http


# class TranportePublico(http.Controller):
#     @http.route('/tranporte_publico/tranporte_publico', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tranporte_publico/tranporte_publico/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tranporte_publico.listing', {
#             'root': '/tranporte_publico/tranporte_publico',
#             'objects': http.request.env['tranporte_publico.tranporte_publico'].search([]),
#         })

#     @http.route('/tranporte_publico/tranporte_publico/objects/<model("tranporte_publico.tranporte_publico"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tranporte_publico.object', {
#             'object': obj
#         })

