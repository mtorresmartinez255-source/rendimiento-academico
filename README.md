# Análisis del rendimiento académico

Proyecto de la asignatura Big Data.

## Objetivo

Analizar el rendimiento académico de los estudiantes e identificar
patrones relacionados con sus calificaciones de matemáticas,
lectura y escritura.

## Dataset

Students Performance in Exams - Kaggle.

Fuente:
https://www.kaggle.com/datasets/spscientist/students-performance-in-exams

El dataset contiene 1000 registros y 8 variables.

## Ejecución inicial

python src/analysis.py

## Limpieza y preprocesamiento

- Normalización de los nombres de las columnas.
- Eliminación de espacios innecesarios en variables de texto.
- Conversión de las calificaciones a valores numéricos.
- Validación de calificaciones entre 0 y 100.
- Eliminación de registros incompletos.
- Revisión de filas idénticas.
- Conservación de posibles coincidencias entre estudiantes,
  debido a que el dataset no contiene identificadores individuales.
- Generación de un nuevo CSV sin modificar el dataset original.
