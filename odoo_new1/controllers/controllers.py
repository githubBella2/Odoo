# -*- coding: utf-8 -*-
# from odoo import http


# class OdooNew1(http.Controller):
#     @http.route('/odoo_new1/odoo_new1', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/odoo_new1/odoo_new1/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('odoo_new1.listing', {
#             'root': '/odoo_new1/odoo_new1',
#             'objects': http.request.env['odoo_new1.odoo_new1'].search([]),
#         })

#     @http.route('/odoo_new1/odoo_new1/objects/<model("odoo_new1.odoo_new1"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('odoo_new1.object', {
#             'object': obj
#         })

