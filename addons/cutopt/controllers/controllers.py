# -*- coding: utf-8 -*-
# from odoo import http


# class Cutoptim(http.Controller):
#     @http.route('/cutoptim/cutoptim', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cutoptim/cutoptim/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('cutoptim.listing', {
#             'root': '/cutoptim/cutoptim',
#             'objects': http.request.env['cutoptim.cutoptim'].search([]),
#         })

#     @http.route('/cutoptim/cutoptim/objects/<model("cutoptim.cutoptim"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cutoptim.object', {
#             'object': obj
#         })

