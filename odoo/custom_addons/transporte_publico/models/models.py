# from odoo import models, fields, api


# class tranporte_publico(models.Model):
#     _name = 'tranporte_publico.tranporte_publico'
#     _description = 'tranporte_publico.tranporte_publico'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

