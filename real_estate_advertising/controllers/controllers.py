# -*- coding: utf-8 -*-
# from odoo import http


# class RealEstateAdvertising(http.Controller):
#     @http.route('/real_estate_advertising/real_estate_advertising', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/real_estate_advertising/real_estate_advertising/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('real_estate_advertising.listing', {
#             'root': '/real_estate_advertising/real_estate_advertising',
#             'objects': http.request.env['real_estate_advertising.real_estate_advertising'].search([]),
#         })

#     @http.route('/real_estate_advertising/real_estate_advertising/objects/<model("real_estate_advertising.real_estate_advertising"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('real_estate_advertising.object', {
#             'object': obj
#         })

