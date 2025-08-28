# -*- coding: utf-8 -*-

from odoo import models, fields, api


class master_item(models.Model):
    _name = "master_item"
    _description = "Master Items/Barang"
    _rec_name = "kode_barang"  # Menggunakan kode_barang sebagai display name
    
    kode_barang = fields.Char(string="Kode Barang", required=True)
    nama_barang = fields.Text(string="Nama Barang", required=True)
    harga_jual = fields.Integer("Harga Jual", required=True)
    stok = fields.Integer("Stok", required=True)

    customer_ids = fields.Many2many(
        "master_customer",
        "master_transaksi_penjualan",
        "kode_barang",
        "kode_customer",
        string="Pelanggan Customer",
    )
    # @api.depends
    
    # def get_data_transaksi(self):
    #     self._cr.execute("""
    #         SELECT tp.kode_barang_id, tp.kode_customer_id, b.nama_barang, c.nama_customer
    #         FROM master_transaksi_penjualan tp
    #         INNER JOIN master_item b ON tp.kode_barang_id = b.id
    #         INNER JOIN master_customer c ON tp.kode_customer_id = c.id
    #     """)
    #     return self._cr.fetchall()
    # def _value_pc(self):
    #     for record in self:
    #         record.value2 = float(record.value) / 100
