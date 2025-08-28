# -*- coding: utf-8 -*-

import psycopg2
from odoo import models, fields, api

# from . import master_item

import datetime

from odoo.exceptions import UserError


class master_transaksi_penjualan(models.Model):
    _name = "master_transaksi_penjualan"
    _description = "Transaksi Penjualan"

    id = fields.Integer(primary_key=True)
    kode_barang = fields.Many2one(
        "master_item", string="Kode Barang", required=True, ondelete="cascade"
    )
    kode_customer = fields.Many2one(
        "master_customer", string="Kode Customer", required=True, ondelete="cascade"
    )

    nama_barang = fields.Text(
        string="Nama Barang", related="kode_barang.nama_barang", store=True
    )
    harga_jual = fields.Integer(
        string="Harga Satuan", related="kode_barang.harga_jual", store=True
    )
    jumlah = fields.Float(string="Jumlah", required=True)
    harga_total = fields.Float(
        string="Harga Total", store=True, compute="_compute_harga_total"
    )
    tanggal = fields.Datetime(
        string="Tanggal Transaksi", required=True, default=fields.Datetime.now
    )

    # @api.model
    @api.depends("jumlah", "harga_jual")
    def _compute_harga_total(self):
        for record in self:
            record.harga_total = record.jumlah * record.harga_jual

    def _check_stock(self):
        for record in self:
            item = self.env["master_item"].browse(record.kode_barang.id)
            if item.stok < record.jumlah:
                raise UserError(f"Stok tidak cukup untuk barang {item.nama_barang}")
            print("Berhasil")

    def _update_stock(self):
        for record in self:
            item = self.env["master_item"].browse(record.kode_barang.id)
            item.stok -= record.jumlah

    def create(self, vals):
        # Validasi stok saat pembuatan record baru
        record = super(master_transaksi_penjualan, self).create(vals)
        record._check_stock()
        record._update_stock()
        return record

    def write(self, vals):
        # Validasi stok saat pembaruan record
        res = super(master_transaksi_penjualan, self).write(vals)
        self._check_stock()
        self._update_stock()
        return res


# class ReportWizard(models.TransientModel):
#     _name = 'report.wizard'
#     _description = 'Report Wizard'

#     date_from = fields.Date(string='Start Date')
#     date_to = fields.Date(string='End Date')
#     month = fields.Selection([
#         ('january', 'January'),
#         ('february', 'February'),
#         ('march', 'March'),
#         ('april', 'April'),
#         ('may', 'May'),
#         ('june', 'June'),
#         ('july', 'July'),
#         ('august', 'August'),
#         ('sept', 'September'),
#         ('oct', 'October'),
#         ('nov', 'November'),
#         ('des', 'December')

#     ], string='Month')

#     def generate_report(self):
#         data = {
#             'date_from': self.date_from,
#             'date_to': self.date_to,
#             'month': self.month,
#         }
#         return self.env.ref('master_transaksi_penjualan.action_report_transaksi_penjualan').report_action(self, data=data)
