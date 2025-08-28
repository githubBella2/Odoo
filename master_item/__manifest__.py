# -*- coding: utf-8 -*-
{
    "name": "master_item",
    "summary": "Short (1 phrase/line) summary of the module's purpose",
    "description": """
Long description of module's purpose
    """,
    "author": "My Company",
    "website": "https://www.yourcompany.com",
    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    "category": "Uncategorized",
    "version": "0.1",
    "sequence": 1,
    # 'menu': [{
    #     'name': 'Menu Utama Modul Saya',
    #     'sequence': 1,
    #     'id': 'my_menu_id',
    #     'parent': False,
    # }],
    # any module necessary for this one to work correctly
    "depends": ["base"],
    # always loaded
    "data": [
        'security/ir.model.access.csv',
        "views/menu.xml",
        # "views/views.xml",
        "views/property.xml",
    ],
    # only loaded in demonstration mode
    "demo": [
        "demo/demo.xml",
    ],

    'installable':True,
    'application':True,
    'autoinstall':False
}
