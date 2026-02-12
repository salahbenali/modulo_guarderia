# -*- coding: utf-8 -*-
from odoo import models, fields

class ServicioGuarderia(models.Model):
    _name = 'guarderia.servicio'
    _description = 'Servicio de Guardería'
    # Herencia por delegación: Hereda de ambos modelos simultáneamente
    _inherits = {
        'hr.employee': 'empleado_id',
        'calendar.event': 'evento_id',
    }

    # Campos de enlace (necesarios para _inherits)
    empleado_id = fields.Many2one(
        'hr.employee', 
        string='Empleado (Monitor)', 
        required=True, 
        ondelete='cascade', 
        auto_join=True,
        index=True
    )
    
    evento_id = fields.Many2one(
        'calendar.event', 
        string='Evento (Horario)', 
        required=True, 
        ondelete='cascade', 
        auto_join=True,
        index=True
    )

    # Campos específicos del servicio de guardería
    descripcion = fields.Text(string='Descripción del Servicio')
    rango_edad = fields.Selection([
        ('0-2', '0 a 2 años'),
        ('3-5', '3 a 5 años'),
        ('6-8', '6 a 8 años'),
        ('9-11', '9 a 11 años')
    ], string='Rango de Edad', required=True)
