import numpy as np
import math

# PASO 1: Dataset extraído del Reglamento de la Konrad Lorenz
documentos_reglamento = [
    "Artículo 41: El promedio ponderado es el resultado de sumar los productos de la calificación por los créditos.",
    "Artículo 49: El estudiante tiene derecho a solicitar supletorios si no asiste a una evaluación por causa justificada.",
    "Artículo 58: La cancelación de una asignatura debe realizarse antes del 50% del periodo académico.",
    "Artículo 92: Las faltas disciplinarias se califican como leves, graves o gravísimas según su naturaleza.",
    "Artículo 33: La pérdida de la calidad de estudiante ocurre por bajo rendimiento académico o sanción disciplinaria.",
    "Artículo 74: Las becas por excelencia académica se otorgan al mejor promedio de cada programa por semestre.",
    "Artículo 55: La asistencia mínima obligatoria a las clases es del 80 por ciento para no reprobar.",
    "Artículo 105: El fraude en exámenes es una falta gravísima que puede llevar a la expulsión.",
    "Artículo 25: La homologación requiere que el contenido de la materia cursada sea equivalente en un 80%.",
    "Artículo 64: El estudiante podrá solicitar reserva de cupo hasta por dos periodos académicos consecutivos."
]

# PASO 2: Funciones de cálculo
def calcular_tf(termino, doc):
    palabras = doc.lower().replace(".", "").replace(",", "").replace(":", "").split()
    if len(palabras) == 0: return 0
    return palabras.count(termino.lower()) / len(palabras)

def calcular_idf(termino, todos_docs):
    n = len(todos_docs)
    df = sum(1 for doc in todos_docs if termino.lower() in doc.lower())
    if df == 0: return 0
    return math.log10(n / df)

def buscar(consulta, documentos):
    palabras_consulta = consulta.lower().split()
    ranking = []
    for doc in documentos:
        score_total = 0
        for palabra in palabras_consulta:
            score_total += calcular_tf(palabra, doc) * calcular_idf(palabra, documentos)
        ranking.append((doc, score_total))
    return sorted(ranking, key=lambda x: x[1], reverse=True)

# PASO 3: Ejecución y Resultados para la Presentación
print("--- EJECUCIÓN DEL BUSCADOR ---")
query = "promedio para becas"
resultados = buscar(query, documentos_reglamento)

for i, (doc, score) in enumerate(resultados[:3], 1):
    print(f"Top {i}: [Score {score:.4f}] {doc}")

# --- Datos para las tablas de la presentación ---
print("\n--- DATOS TABLA DE IDFs ---")
palabras_unicas = set(" ".join(documentos_reglamento).lower().replace(":", "").replace(".", "").split())
idfs = sorted([(p, calcular_idf(p, documentos_reglamento)) for p in palabras_unicas if len(p) > 3], key=lambda x: x[1])

print("IDF más bajos (Comunes):", idfs[:3])
print("IDF más altos (Raros/Clave):", idfs[-3:])