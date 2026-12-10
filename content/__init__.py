"""Contenido versionado de los cursos del campus.

Cada curso declarado aquí se sincroniza en la base de datos al iniciar la app
(ver utils.ensure_content). Para activar un curso nuevo, crea su paquete en
esta carpeta y agrégalo a ALL_COURSES.
"""
from .economia import COURSE as ECONOMIA
from .econometria import COURSE as ECONOMETRIA
from .estadistica import COURSE as ESTADISTICA
from .ia import COURSE as IA
from .bioestadistica import COURSE as BIOESTADISTICA
from .analisis import COURSE as ANALISIS
from .excel import COURSE as EXCEL
from .visualizacion import COURSE as VISUALIZACION

ALL_COURSES = [ESTADISTICA, ECONOMIA, ECONOMETRIA, BIOESTADISTICA, ANALISIS, IA, EXCEL, VISUALIZACION]
