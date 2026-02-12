# -*- coding: utf-8 -*-
{
    'name': "Servicio de Guardería",
    'summary': "Gestión de guardería con herencia delegada (Tarea 14)",
    'description': """
        Módulo para la gestión del servicio de guardería.
        Utiliza herencia por delegación (_inherits) para combinar:
        - Empleado (Monitor/Responsable).
        - Evento de Calendario (Horario/Cita).
    """,
    'author': "User",
    'category': 'Human Resources',
    'version': '0.1',
    'depends': ['base', 'hr', 'calendar'],
    'data': [
        'views/guarderia_views.xml',
        'security/ir.model.access.csv',
    ],
    'application': True,
    'installable': True,
}
