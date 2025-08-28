# -*- coding: utf-8 -*-
# from odoo import http
# from odoo.http import request
# import psycopg2
# class MasterTransaksiPenjualan(http.Controller):

# from odoo import http
# from odoo.http import request

# class ReportController(http.Controller):

#     @http.route('/report/transaksi_penjualan', type='http', auth="user")
#     def report_transaksi_penjualan(self, date_from, date_to, **kw):
#         transaksi_model = request.env['master_transaksi_penjualan']
#         report_data = transaksi_model.get_report_data(date_from, date_to)
#         return request.render('master_transaksi_penjualan.report_transaksi_penjualan', {
#             'docs': report_data,
#         })

# class MyController(http.Controller):
# class MyController(http.Controller):
    # @http.route('/master_transaksi_penjualan/get_all_kode_barang', auth='public')
    # def get_all_kode_barang(self, **kw):
    #     transaksi_penjualan = self.env['master.transaksi.penjualan']
    #     all_data = transaksi_penjualan.read_all_kode_barang()
    #     return http.Response(json.dumps(all_data))
    
    # @http.route('/master_transaksi_penjualan/get_all_kode_barang', auth='public')
    # def get_all_kode_barang(self, **kw):
    #     transaksi_penjualan = self.env['master.transaksi.penjualan']
    #     all_data = transaksi_penjualan.read_all_kode_barang()
    #     return all_data
    
    # @http.route('/master_transaksi_penjualan/custom_query', auth='public')
    # def custom_query(self, **kw):
    #     conn = psycopg2.connect(...)
    #     cur = conn.cursor()
    #     cur.execute("SELECT kolom_barang FROM \"master_transaksi_penjualan\"")
    #     rows = cur.fetchall()
    #     # ... proses data dan render template
    #     return request.render('master_transaksi_penjualan.property', {'data': rows})

    # @http.route('/master_transaksi_penjualan/custom_query', auth='public')
    # def custom_query(self, **kw):
    #     conn = psycopg2.connect(...)
    #     cur = conn.cursor()
    #     cur.execute("SELECT kolom_barang FROM \"master_transaksi_penjualan\"")
    #     rows = cur.fetchall()
    #     # ... proses data dan render template
    #     return request.render('master_transaksi_penjualan.property', {'data': rows})
#     @http.route('/master_transaksi_penjualan/get_all_data', auth='public')
#     def get_all_data(self, **kw):
#         transaksi_penjualan = self.env['master.transaksi.penjualan'].get_all_data()
#         # Lakukan sesuatu dengan data transaksi_penjualan
#         return 'Data transaksi penjualan: %s' % transaksi_penjualan

#     @http.route('/master_transaksi_penjualan/master_transaksi_penjualan', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/master_transaksi_penjualan/master_transaksi_penjualan/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('master_transaksi_penjualan.listing', {
#             'root': '/master_transaksi_penjualan/master_transaksi_penjualan',
#             'objects': http.request.env['master_transaksi_penjualan.master_transaksi_penjualan'].search([]),
#         })

#     @http.route('/master_transaksi_penjualan/master_transaksi_penjualan/objects/<model("master_transaksi_penjualan.master_transaksi_penjualan"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('master_transaksi_penjualan.object', {
#             'object': obj
#         })

