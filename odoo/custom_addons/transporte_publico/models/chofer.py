from odoo import fields, models

class Chofer(models.Model):
    _name = 'transporte.chofer'
    _description = 'Chofer de transporte'

    name = fields.Char(string='Nombre', required=True)
    
    codigo = fields.Char(string='Código', required=True)
    
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('en_ruta', 'En ruta'),
        ('descanso', 'En descanso'),
    ], string='Estado', default='disponible')
    
    ruta_id = fields.Many2many('transporte.ruta', string='Rutas')