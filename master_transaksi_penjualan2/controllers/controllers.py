# -*- coding: utf-8 -*-
# from odoo import http


# class MasterTransaksiPenjualan2(http.Controller):
#     @http.route('/master_transaksi_penjualan2/master_transaksi_penjualan2', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/master_transaksi_penjualan2/master_transaksi_penjualan2/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('master_transaksi_penjualan2.listing', {
#             'root': '/master_transaksi_penjualan2/master_transaksi_penjualan2',
#             'objects': http.request.env['master_transaksi_penjualan2.master_transaksi_penjualan2'].search([]),
#         })

#     @http.route('/master_transaksi_penjualan2/master_transaksi_penjualan2/objects/<model("master_transaksi_penjualan2.master_transaksi_penjualan2"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('master_transaksi_penjualan2.object', {
#             'object': obj
#         })

