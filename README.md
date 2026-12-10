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

## Requisitos

- Python 3.14 (proyecto desarrollado con Python 3.14.4).
- Git.
- Dependencias incluidas en requirements.txt.

## Instalación

Clonar el repositorio utilizando su URL de GitHub:

    git clone https://github.com/mtorresmartinez255-source/rendimiento-academico.git
    cd rendimiento-academico

Crear un entorno virtual:

    python3 -m venv .venv

Activar el entorno en Linux:

    source .venv/bin/activate

En Windows:

    .venv\Scripts\activate

Instalar las dependencias:

    python -m pip install -r requirements.txt

## Ejecución

Desde la carpeta principal del proyecto:

    python src/analysis.py

El programa realiza la exploración, limpieza, análisis y generación
de visualizaciones automáticamente.

## Resultados

| Indicador | Resultado |
| --- | ---: |
| Registros analizados | 1000 |
| Valores faltantes | 0 |
| Registros duplicados | 0 |
| Calificaciones inválidas | 0 |
| Promedio general | 67.77 |
| Promedio de matemáticas | 66.09 |
| Promedio de lectura | 69.17 |
| Promedio de escritura | 68.05 |
| Promedio con curso de preparación | 72.67 |
| Promedio sin curso de preparación | 65.04 |
| Rendimiento bajo | 28.5% |
| Rendimiento medio | 51.7% |
| Rendimiento alto | 19.8% |

## Conclusiones

Después de analizar los 1000 registros, se encontró que el dataset
no presentaba valores faltantes, duplicados ni calificaciones
fuera del rango permitido.

Lectura fue la materia con el promedio más alto, mientras que
matemáticas presentó el promedio más bajo.

Los estudiantes que completaron el curso de preparación obtuvieron
un promedio 7.63 puntos superior al de quienes no lo realizaron.

También se encontraron diferencias en el rendimiento según el nivel
educativo de los padres y el tipo de alimentación registrado.

La mayoría de los estudiantes presentó un rendimiento medio,
representando el 51.7% del total.

Estos resultados permiten identificar patrones en el desempeño
académico, aunque no demuestran que exista una relación directa
de causa y efecto.

El uso de Git, los entornos virtuales y la documentación permite
preparar el proyecto para su ejecución en otras computadoras.

## Resultados generados

- outputs/students_clean.csv
- outputs/students_processed.csv
- outputs/graficas/01_promedio_materias.png
- outputs/graficas/02_curso_preparacion.png
- outputs/graficas/03_educacion_padres.png
- outputs/graficas/04_niveles_rendimiento.png
- outputs/graficas/05_tipo_alimentacion.png

## Herramientas utilizadas

Python, Pandas, Matplotlib, Seaborn, Git y GitHub.
