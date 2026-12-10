from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET = BASE_DIR / "data" / "StudentsPerformance.csv"
OUTPUTS = BASE_DIR / "outputs"

OUTPUTS.mkdir(exist_ok=True)

df = pd.read_csv(DATASET)

print("=" * 60)
print("ANALISIS DEL RENDIMIENTO ACADEMICO")
print("=" * 60)

print("\n=== DIMENSIONES DEL DATASET ===")
print("Registros:", df.shape[0])
print("Columnas:", df.shape[1])

print("\n=== VARIABLES ===")
for columna in df.columns:
    print("-", columna)

print("\n=== TIPOS DE DATOS ===")
print(df.dtypes)

print("\n=== PRIMEROS CINCO REGISTROS ===")
print(df.head().to_string())

print("\n=== VALORES FALTANTES ===")
print(df.isnull().sum())

print("\n=== REGISTROS DUPLICADOS ===")
print(df.duplicated().sum())

print("\n=== ESTADISTICAS DESCRIPTIVAS ===")
print(df.describe().round(2).to_string())

print("\nExploracion inicial completada correctamente.")

# Limpieza y preprocesamiento
print("\n" + "=" * 60)
print("LIMPIEZA Y PREPROCESAMIENTO")
print("=" * 60)

registros_originales = len(df)

# Normalizar nombres de columnas
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace("/", "_", regex=False)
)

# Normalizar variables de texto
for columna in df.select_dtypes(include=["object", "string"]).columns:
    df[columna] = df[columna].str.strip().str.lower()
    df[columna] = df[columna].replace("", pd.NA)

# Validar calificaciones
calificaciones = [
    "math_score",
    "reading_score",
    "writing_score"
]

for columna in calificaciones:
    df[columna] = pd.to_numeric(df[columna], errors="coerce")

    invalidos = (
        (df[columna] < 0) |
        (df[columna] > 100)
    )

    print(f"Calificaciones invalidas en {columna}: {invalidos.sum()}")

    df.loc[invalidos, columna] = float("nan")

# Eliminar registros incompletos
faltantes = df.isna().any(axis=1).sum()
df = df.dropna()

# Revisar coincidencias exactas
duplicados = df.duplicated().sum()

# Se conservan porque no existe un identificador individual
# que permita confirmar que pertenecen al mismo estudiante.

print("\n=== RESULTADOS DE LA LIMPIEZA ===")
print("Registros originales:", registros_originales)
print("Registros incompletos eliminados:", faltantes)
print("Filas identicas detectadas:", duplicados)
print("Registros finales:", len(df))
print("Registros eliminados:", registros_originales - len(df))
print("Valores faltantes restantes:", df.isna().sum().sum())

# Guardar dataset procesado
df.to_csv(OUTPUTS / "students_clean.csv", index=False)

print("\nDataset limpio generado correctamente.")

# Creacion de nuevas variables
print("\n" + "=" * 60)
print("NUEVAS VARIABLES")
print("=" * 60)

df["average_score"] = df[calificaciones].mean(axis=1)

df["performance_level"] = pd.cut(
    df["average_score"],
    bins=[0, 60, 80, float("inf")],
    labels=["Bajo", "Medio", "Alto"],
    right=False
)

print("\n=== PROMEDIO POR ESTUDIANTE ===")
print(df[calificaciones + [
    "average_score", "performance_level"
]].head(10).round(2).to_string())

print("\n=== CLASIFICACION DEL RENDIMIENTO ===")
print(df["performance_level"].value_counts())

df.to_csv(
    OUTPUTS / "students_processed.csv",
    index=False
)

print("\n" + "=" * 60)
print("ANALISIS ESTADISTICO")
print("=" * 60)

# Analisis 1: Promedio por materia
print("\n1. PROMEDIO POR MATERIA")

promedio_materias = df[calificaciones].mean()
print(promedio_materias.round(2))

# Analisis 2: Curso de preparacion
print("\n2. INFLUENCIA DEL CURSO DE PREPARACION")

promedio_curso = df.groupby(
    "test_preparation_course"
)["average_score"].mean()

print(promedio_curso.round(2))

# Analisis 3: Educacion de los padres
print("\n3. NIVEL EDUCATIVO DE LOS PADRES")

promedio_padres = df.groupby(
    "parental_level_of_education"
)["average_score"].mean().sort_values(ascending=False)

print(promedio_padres.round(2))

# Analisis 4: Distribucion del rendimiento
print("\n4. PORCENTAJE POR NIVEL DE RENDIMIENTO")

distribucion = df["performance_level"].value_counts(
    normalize=True
) * 100

print(distribucion.round(2))

# Analisis 5: Tipo de alimentacion
print("\n5. RENDIMIENTO SEGUN TIPO DE ALIMENTACION")

promedio_alimentacion = df.groupby(
    "lunch"
)["average_score"].mean()

print(promedio_alimentacion.round(2))

# Analisis 6: Promedio general
print("\n6. PROMEDIO GENERAL")

promedio_general = df["average_score"].mean()

print(f"Promedio general: {promedio_general:.2f}")

print("\nAnalisis estadistico completado correctamente.")
