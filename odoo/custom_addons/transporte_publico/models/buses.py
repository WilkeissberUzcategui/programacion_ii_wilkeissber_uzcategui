from odoo import fields, models


class Bus(models.Model):
    _name = 'transporte.bus'
    _description = 'Bus disponible para operación y rutas'

    name = fields.Char(string='Número de unidad / Nombre', required=True)
    
    placa = fields.Char(string='Placa', required=True)
    
    capacidad = fields.Integer(string='Capacidad de pasajeros')
    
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
    
    ruta_id = fields.Many2one('transporte.ruta', string='Ruta')