# -*- coding: utf-8 -*-
# from odoo import http


# class MasterItem(http.Controller):
#     @http.route('/master_item/master_item', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/master_item/master_item/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('master_item.listing', {
#             'root': '/master_item/master_item',
#             'objects': http.request.env['master_item.master_item'].search([]),
#         })

#     @http.route('/master_item/master_item/objects/<model("master_item.master_item"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('master_item.object', {
#             'object': obj
#         })

