from odoo import api, fields, models


class Ruta(models.Model):
    _name = 'transporte.ruta'
    _description = 'Ruta de transporte'

    name = fields.Char(string='Nombre de la ruta', required=True)
    
    origen = fields.Char(string='Origen')
    
    destino = fields.Char(string='Destino')
    
    bus_id = fields.One2many('transporte.bus', 'ruta_id', string='Buses')
    
    chofer_id = fields.Many2many('transporte.chofer', string='Choferes')
    
    total_buses = fields.Integer(string='Total de buses', compute='_compute_totales')
    
    capacidad_total = fields.Integer(string='Capacidad total', compute='_compute_totales')

    @api.depends('bus_id', 'bus_id.capacidad')
    def _compute_totales(self):
        for ruta in self:
            ruta.total_buses = len(ruta.bus_id)
            ruta.capacidad_total = sum(ruta.bus_id.mapped('capacidad'))