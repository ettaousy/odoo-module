# -*- coding: utf-8 -*-
{
'name': "cutopt",
'summary': "Optimisez la découpe de vos matières premières",

'description': """Cette application vous permet d'optimiser la découpe de vos matières premiers""",

'author': "Maxware Technology",
'website': "https://www.maxware.ma",
'application': True,

# Categories can be used to filter modules in modules listing
# Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
# for the full list
'category': 'Uncategorized',
'version': '0.1',

# any module necessary for this one to work correctly
'depends': ['base'],

# always loaded
'data': [
'security/optim_security.xml',
'security/ir.model.access.csv',
'views/views.xml',
'views/templates.xml',
'views/optim.xml',
],
# only loaded in demonstration mode
'demo': [
'demo/demo.xml',
],
}
