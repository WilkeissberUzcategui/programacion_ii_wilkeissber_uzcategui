from odoo import fields, models


class Chofer(models.Model):
    _name = 'transporte.chofer'
    _description = 'Bus disponible para operación y rutas'

    name = fields.Char(string='Nombre', required=True)
    
    codigo = fields.Char(string='Codigo', required=True)
    
    tipo_bus = fields.Selection([
        ('urbano', 'Urbano'),
        ('interprovincial', 'Interprovincial'),
        ('escolar', 'Escolar / Institucional'),
        ('turismo', 'Turismo'),
    ], string='Tipo de bus')
    
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('en_ruta', 'En ruta'),
        ('mantenimiento', 'En mantenimiento'),
        ('fuera_servicio', 'Fuera de servicio'),
    ], string='Estado', default='disponible')

    ruta_ids = fields.Many2many('transporte.ruta', string='Rutas')