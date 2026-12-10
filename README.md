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

## Nuevas variables

- average_score: promedio de las calificaciones de matemáticas,
  lectura y escritura.
- performance_level: clasificación del rendimiento académico.

### Criterios de clasificación

- Bajo: promedio menor a 60.
- Medio: promedio desde 60 hasta menos de 80.
- Alto: promedio desde 80 hasta 100.

Estos intervalos fueron definidos para facilitar la interpretación
de los resultados y no representan una escala oficial.

## Análisis realizados

1. Promedio de calificaciones por materia.
2. Comparación según el curso de preparación.
3. Rendimiento según la educación de los padres.
4. Distribución porcentual del rendimiento académico.
5. Comparación según el tipo de alimentación.
6. Promedio general de los estudiantes.

Las comparaciones muestran asociaciones estadísticas y no
demuestran relaciones de causa y efecto.

## Visualizaciones

El programa genera automáticamente cinco gráficas:

1. Promedio de calificaciones por materia.
2. Rendimiento según el curso de preparación.
3. Rendimiento según la educación de los padres.
4. Distribución porcentual del rendimiento académico.
5. Rendimiento según el tipo de alimentación.

Las imágenes se guardan en outputs/graficas/ en formato PNG.
No es necesario abrir una interfaz gráfica para ejecutar el programa.
