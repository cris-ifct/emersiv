import pandas as pd
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from collections import Counter
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Configuración general
ARCHIVO = "02 - sentimientos-parrafos-compara-03.xls"
SENTIMIENTOS = ["Alegria", "Miedo", "Tristeza", "Neutro", "Sorpresa"]  # Ajustar según hojas reales
COLORS = {
    "Alegria": "gold",
    "Miedo": "navy",
    "Tristeza": "dimgray",
    "Neutro": "firebrick",
    "Sorpresa": "mediumseagreen"
}

COLORMAPS = {  # Para nubes de palabras
    "Alegria": "spring",
    "Miedo": "winter",
    "Tristeza": "cool",
    "Neutro": "autumn",
    "Sorpresa": "viridis"
}

# Función para procesar texto
def procesar_texto(texto):
    stop_words = set(stopwords.words("spanish"))
    palabras = word_tokenize(str(texto).lower(), language="spanish")
    return [p for p in palabras if p.isalpha() and p not in stop_words]

# Función para graficar frecuencias
def graficar_frecuencias(frecuencia, sentimiento):
    palabras = [p[0] for p in frecuencia.most_common(10)]
    counts = [p[1] for p in frecuencia.most_common(10)]
    plt.barh(palabras, counts, color=COLORS[sentimiento])  # ← Usar COLORES directamente
    plt.title(f"Palabras más frecuentes en {sentimiento}")
    plt.gca().invert_yaxis()
    plt.show()

# Función para generar nube de palabras
def generar_nube(textos, sentimiento):
    texto_completo = " ".join(textos)
    nube = WordCloud(
        width=800,
        height=400,
        background_color="white",
        colormap=COLORMAPS[sentimiento],
        stopwords=stopwords.words("spanish")
    ).generate(texto_completo)
    
    plt.figure(figsize=(10, 5))
    plt.imshow(nube, interpolation="bilinear")
    plt.axis("off")
    plt.title(f"Palabras Clave en '{sentimiento}'")
    plt.show()

# Procesar todos los sentimientos
for sentimiento in SENTIMIENTOS:
    print(f"\nProcesando: {sentimiento}")
    
    # Cargar datos
    df = pd.read_excel(ARCHIVO, sheet_name=sentimiento, header=None)
    textos = df[0].dropna().tolist()  # Eliminar NaN y convertir a lista
    
    # Procesar palabras
    palabras = []
    for texto in textos:
        palabras.extend(procesar_texto(texto))
    
    # Calcular frecuencia
    frecuencia = Counter(palabras)
    print(f"Top 10 en {sentimiento}:", frecuencia.most_common(10))
    
    # Generar visualizaciones
    graficar_frecuencias(frecuencia, sentimiento)
    generar_nube(textos, sentimiento)