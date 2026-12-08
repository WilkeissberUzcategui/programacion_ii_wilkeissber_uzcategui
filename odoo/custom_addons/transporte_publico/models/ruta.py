from odoo import fields, models


class Ruta(models.Model):
    _name = 'transporte.ruta'
    _description = 'Ruta de transporte'

    
    name = fields.Char(string='Nombre de la ruta', required=True)
    
    origen = fields.Char(string='Origen')
    
    destino = fields.Char(string='Destino')

    bus_ids = fields.One2many('transporte.bus', 'ruta_id', string='Buses')

    chofer_ids = fields.Many2many('transporte.chofer', string='Choferes')