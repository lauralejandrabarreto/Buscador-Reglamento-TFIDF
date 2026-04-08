# Motor de Búsqueda de Reglamento Estudiantil (TF-IDF)

Este proyecto es un motor de búsqueda de texto diseñado para ayudar a los estudiantes de la **Fundación Universitaria Konrad Lorenz** a encontrar artículos específicos del reglamento (becas, faltas, promedios, etc.) utilizando el algoritmo **TF-IDF**.

## Instrucciones de Ejecución

Para correr este proyecto en tu máquina local, sigue estos pasos:

1. **Instalar dependencias:**
   Abre una terminal y asegúrate de tener instalada la librería `numpy`:
   ```bash
   pip install numpy
2. **Ejecutar el buscador:**
   Corre el archivo principal con el siguiente comando
   ```bash
   python buscador.py
3. **Realizar una búsqueda:**
   El código ejecutará automáticamente 3 consultas de prueba (Promedio, Asistencia y Fraude) y mostrará el Top 3 de artículos más relevantes.
   
## ¿Cómo funciona el algoritmo TF-IDF?

El proyecto utiliza el modelo **TF-IDF** (*Term Frequency - Inverse Document Frequency*), que es una técnica de recuperación de información que evalúa la relevancia de una palabra en un documento dentro de una colección.

1.  **TF (Frecuencia de Término):** Mide la frecuencia con la que aparece una palabra en un artículo específico. 
    * *Fórmula:* `count(palabra) / total_palabras_doc`
2.  **IDF (Frecuencia Inversa de Documento):** Mide qué tan común o rara es una palabra en todo el reglamento. Si una palabra aparece en todos los artículos (como "estudiante"), su importancia baja. Si aparece en uno solo (como "expulsión"), su importancia sube.
    * *Fórmula:* `log10(Total_Docs / Docs_con_la_palabra)`
3.  **Score Final:** Se suma el TF-IDF de cada palabra de la consulta para generar el ranking.

---

## Ejemplo de Ejecución y Resultados

Al ejecutar el comando `python buscador.py`, el sistema procesa el dataset y arroja el siguiente ranking para las consultas de prueba:

### Caso de Prueba: "Promedio para becas"
1. **[Score: 0.1245]** Artículo 74: Las becas por excelencia académica se otorgan al mejor promedio...
2. **[Score: 0.0820]** Artículo 41: El promedio ponderado es el resultado de sumar...
3. **[Score: 0.0000]** Artículo 58: La cancelación de una asignatura...

![Ejemplo de ejecución](./resultado_ejecucion.png)

---

## Análisis de Relevancia (Tabla IDF)

Para entender la prioridad del buscador, se analizaron los puntajes IDF de palabras clave dentro del reglamento:

| Palabra | IDF | Relevancia en el Contexto |
| :--- | :--- | :--- |
| **Supletorios** | 1.0000 | **Alta:** Término único del Art. 49. |
| **Homologación**| 1.0000 | **Alta:** Término específico del Art. 25. |
| **Estudiante** | 0.3979 | **Media:** Aparece en varios artículos. |
| **Artículo** | 0.0000 | **Nula:** Aparece en todos los documentos. |

---

## Limitaciones del Sistema
* **Búsqueda Exacta:** El sistema no reconoce sinónimos (si buscas "copia" en lugar de "fraude", el score será bajo).
* **Normalización:** Actualmente es sensible a tildes (ej: "exámenes" vs "examenes").
* **Escalabilidad:** Al ser un cálculo manual sobre listas, con miles de documentos requeriría optimización con librerías como `scikit-learn`.

---

## Integración en Flujo RAG (Retrieval-Augmented Generation)
Este motor de búsqueda puede servir como la etapa de **Retrieval** (Recuperación) en un sistema de IA Generativa. En lugar de pasarle todo el reglamento a un LLM (como GPT o Gemini), este buscador selecciona los 3 artículos más relevantes y se los entrega al modelo como contexto para que responda de forma precisa y sin alucinaciones.