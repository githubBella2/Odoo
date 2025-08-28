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
    nomor_transaksi = fields.Char(string="Nomor Transaksi")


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

    # def _generate_nomor_transaksi(self):
    #     # Get the current date
    #     today = datetime.datetime.now().strftime("%d%m%y")

    #     # Find the last transaction created today
    #     last_transaction = self.search(
    #         [("nomor_transaksi", "like", f"PJL-{today}-%")], order="id desc", limit=1
    #     )

    #     if last_transaction:
    #         # Extract the last 4 digits and increment it
    #         last_number = int(last_transaction.nomor_transaksi[-4:])
    #         new_number = last_number + 1
    #     else:
    #         # If no transaction exists for today, start with 1
    #         new_number = 1

    #     # Format the transaction number
    #     return f"PJL-{today}-{new_number:04d}"

    def create(self, vals):
        # Generate nomor_transaksi before saving
        # if not vals.get('nomor_transaksi'):
        #     vals['nomor_transaksi'] = self._generate_nomor_transaksi()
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
