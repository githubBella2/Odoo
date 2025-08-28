# -*- coding: utf-8 -*-

from odoo import models, fields, api


class master_customer(models.Model):
    _name = 'master_customer'
    _description = 'Master Customer'
    _rec_name = "kode_customer"  # Menggunakan kode_barang sebagai display name

    kode_customer =  fields.Char(string="Kode Customer", required=True)
    nama_customer = fields.Text(string="Nama Customer")
    
    item_ids = fields.Many2many('master_item','master_transaksi_penjualan','kode_customer','kode_barang',string='Item Barang')
