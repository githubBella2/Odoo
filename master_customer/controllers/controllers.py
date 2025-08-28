# -*- coding: utf-8 -*- 
# from odoo import http


# class MasterCustomer(http.Controller):
#     @http.route('/master_customer/master_customer', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/master_customer/master_customer/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('master_customer.listing', {
#             'root': '/master_customer/master_customer',
#             'objects': http.request.env['master_customer.master_customer'].search([]),
#         })

#     @http.route('/master_customer/master_customer/objects/<model("master_customer.master_customer"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('master_customer.object', {
#             'object': obj
#         })

