from wordcloud import WordCloud
import matplotlib.pyplot as plt

def generar_nube(textos, sentimiento):
    texto_completo = " ".join(textos)
    nube = WordCloud(
        width=800,
        height=400,
        background_color="white",
        colormap="viridis",  # Cambia el color según el sentimiento
        stopwords=stopwords.words("spanish")
    ).generate(texto_completo)
    
    plt.figure(figsize=(10, 5))
    plt.imshow(nube, interpolation="bilinear")
    plt.axis("off")
    plt.title(f"Palabras Clave en '{sentimiento}'")
    plt.show()

# Ejemplo para Alegría
generar_nube(textos_alegria, "Alegría")