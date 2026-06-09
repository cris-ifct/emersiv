import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
import matplotlib.patches as patches

# ----------------------
# Función para calcular Fleiss' Kappa
def fleiss_kappa(rating_matrix):
    """
    rating_matrix: matriz (N textos x k categorías) con el número de raters que asignaron cada categoría.
    Se asume que cada texto fue evaluado por el mismo número de raters (n).
    """
    N, k = rating_matrix.shape
    n = np.sum(rating_matrix[0])  # número de evaluadores por texto
    # Proporción de todas las asignaciones a cada categoría
    p_j = np.sum(rating_matrix, axis=0) / (N * n)
    # Para cada texto, calcular el acuerdo
    P_i = (np.sum(rating_matrix * (rating_matrix - 1), axis=1)) / (n * (n - 1))
    P_bar = np.mean(P_i)
    P_e = np.sum(p_j ** 2)
    kappa = (P_bar - P_e) / (1 - P_e)
    return kappa

# ----------------------
# Cargar los datos de emociones (hojas de sentimientos)
alegria = pd.read_excel("02 - sentimientos-parrafos-compara-02.xls", sheet_name="Alegria")
sorpresa = pd.read_excel("02 - sentimientos-parrafos-compara-02.xls", sheet_name="Sorpresa")
miedo = pd.read_excel("02 - sentimientos-parrafos-compara-02.xls", sheet_name="Miedo")
tristeza = pd.read_excel("02 - sentimientos-parrafos-compara-02.xls", sheet_name="Tristeza")
neutro = pd.read_excel("02 - sentimientos-parrafos-compara-02.xls", sheet_name="Neutro")

# Cargar los datos de los anotadores
anotador1 = pd.read_excel("02 - sentimientos-parrafos-compara-02.xls", sheet_name="Anotador-01")
anotador2 = pd.read_excel("02 - sentimientos-parrafos-compara-02.xls", sheet_name="Anotador-02")
anotador3 = pd.read_excel("02 - sentimientos-parrafos-compara-02.xls", sheet_name="Anotador-03")

# Asignar IDs a los textos de emociones
def asignar_ids(df, prefijo):
    df["ID"] = [f"{prefijo}{i+1}" for i in range(len(df))]
    return df

alegria = asignar_ids(alegria, "A")
sorpresa = asignar_ids(sorpresa, "S")
miedo = asignar_ids(miedo, "M")
tristeza = asignar_ids(tristeza, "T")
neutro = asignar_ids(neutro, "N")

# Unir todas las hojas de emociones en un solo DataFrame y guardar con IDs
df_total = pd.concat([alegria, sorpresa, miedo, tristeza, neutro], ignore_index=True)
df_total.to_excel("textos_con_ids.xlsx", index=False)

# ----------------------
# Función para convertir "x" a 1 y valores vacíos a 0
def convertir_a_numerico(df):
    return df.replace({"x": 1, np.nan: 0})

# Se asume que en cada hoja de anotador la primera columna es "TEXTO" y las siguientes 5 columnas son las emociones.
anotador1_num = convertir_a_numerico(anotador1.iloc[:, 1:6])
anotador2_num = convertir_a_numerico(anotador2.iloc[:, 1:6])
anotador3_num = convertir_a_numerico(anotador3.iloc[:, 1:6])

# Obtener la emoción dominante para cada anotador (la columna con el mayor valor por fila)
def obtener_emocion(df):
    return df.idxmax(axis=1)

emociones_a1 = obtener_emocion(anotador1_num)
emociones_a2 = obtener_emocion(anotador2_num)
emociones_a3 = obtener_emocion(anotador3_num)

# Crear DataFrame de comparación utilizando la columna "TEXTO" (se asume que es idéntica en los 3)
comparacion = pd.DataFrame({
    "TEXTO": anotador1["TEXTO"],
    "Anotador-01": emociones_a1,
    "Anotador-02": emociones_a2,
    "Anotador-03": emociones_a3
})

# Identificar desacuerdos: se considera acuerdo si las tres emociones coinciden
comparacion["Desacuerdo"] = ~((comparacion["Anotador-01"] == comparacion["Anotador-02"]) &
                              (comparacion["Anotador-01"] == comparacion["Anotador-03"]))

print("Textos con desacuerdos:")
print(comparacion[comparacion["Desacuerdo"]])

# Guardar el DataFrame de comparación en un archivo TSV para facilitar su manejo en planillas
comparacion.to_csv("comparacion_anotadores.tsv", index=False, sep='\t')
print("\nEl DataFrame de comparación se ha guardado en 'comparacion_anotadores.tsv'.")

# ----------------------
# Estadísticas descriptivas
total_textos = len(comparacion)
acuerdos = total_textos - comparacion["Desacuerdo"].sum()
desacuerdos = comparacion["Desacuerdo"].sum()

estadisticas = {
    "Total textos": total_textos,
    "Acuerdos (todos coinciden)": acuerdos,
    "Desacuerdos (al menos un evaluador difiere)": desacuerdos,
    "Proporción de acuerdos": acuerdos / total_textos,
    "Proporción de desacuerdos": desacuerdos / total_textos
}

print("\nEstadísticas descriptivas:")
for k, v in estadisticas.items():
    print(f"{k}: {v}")

# ----------------------
# Construir la matriz de votos para Fleiss' Kappa:
categorias = ["ALEGRIA", "SORPRESA", "MIEDO", "TRISTEZA", "NEUTRO"]
rating_matrix = []
for i, row in comparacion.iterrows():
    counts = [((row["Anotador-01"] == cat) + (row["Anotador-02"] == cat) + (row["Anotador-03"] == cat)) for cat in categorias]
    rating_matrix.append(counts)
rating_matrix = np.array(rating_matrix)

# Calcular Fleiss' Kappa
kappa_fleiss = fleiss_kappa(rating_matrix)
print(f"\nCoeficiente Fleiss Kappa: {kappa_fleiss:.2f}")

# ----------------------
# Gráfica existente: Conteo de emociones por cada anotador (barras)
conteo_a1 = [anotador1_num[cat].sum() for cat in categorias]
conteo_a2 = [anotador2_num[cat].sum() for cat in categorias]
conteo_a3 = [anotador3_num[cat].sum() for cat in categorias]

x = np.arange(len(categorias))
width = 0.25

plt.figure(figsize=(10, 6))
plt.bar(x - width, conteo_a1, width, label="Anotador-01")
plt.bar(x, conteo_a2, width, label="Anotador-02")
plt.bar(x + width, conteo_a3, width, label="Anotador-03")
plt.xticks(x, categorias)
plt.title("Conteo de emociones por evaluador")
plt.xlabel("Emoción")
plt.ylabel("Cantidad de textos")
plt.legend()
plt.show()

# ----------------------
# Calcular matrices de confusión para cada par y agregarlas
cm_12 = confusion_matrix(emociones_a1, emociones_a2, labels=categorias)
cm_13 = confusion_matrix(emociones_a1, emociones_a3, labels=categorias)
cm_23 = confusion_matrix(emociones_a2, emociones_a3, labels=categorias)
cm_agregado = cm_12 + cm_13 + cm_23

# Crear una función para resaltar una celda en una heatmap
def plot_confusion_with_highlight(matrix, categorias, highlight_cell, title, edgecolor='red'):
    plt.figure(figsize=(8, 6))
    ax = sns.heatmap(matrix, annot=True, fmt="d", cmap="Blues",
                     xticklabels=categorias, yticklabels=categorias, cbar=False)
    plt.title(title)
    # highlight_cell: (row, col)
    rect = patches.Rectangle((highlight_cell[1], highlight_cell[0]), 1, 1, linewidth=3, 
                             edgecolor=edgecolor, facecolor='none')
    ax.add_patch(rect)
    plt.xlabel("Predicción")
    plt.ylabel("Referencia")
    plt.show()

# Excluir la diagonal para buscar confusiones (acuerdos no cuentan)
mask = ~np.eye(len(categorias), dtype=bool)
off_diag = np.where(mask, cm_agregado, np.nan)

# Mayor confusión: se toma el máximo valor de los off-diagonales
max_val = np.nanmax(off_diag)
max_indices = np.argwhere(cm_agregado == max_val)[0]  # primer par (fila, columna)
print(f"Mayor confusión: {categorias[max_indices[0]]} predicho como {categorias[max_indices[1]]} con {max_val} votos.")

# Menor confusión (no cero): se busca el mínimo valor > 0 en los off-diagonales
nonzero = off_diag[off_diag > 0]
if nonzero.size > 0:
    min_val = nonzero.min()
    min_indices = np.argwhere(cm_agregado == min_val)[0]
    print(f"Menor confusión (no cero): {categorias[min_indices[0]]} predicho como {categorias[min_indices[1]]} con {min_val} votos.")
else:
    min_val = 0
    min_indices = (0,0)
    print("No se encontraron confusiones (todos ceros en off-diagonales).")

# ----------------------
# Gráfica 1: Heatmap del cm_agregado con celda de mayor confusión resaltada
plot_confusion_with_highlight(cm_agregado, categorias, max_indices, 
                              title="Matriz de Confusión Agregada\n(Mayor Confusión Resaltada)", edgecolor='red')

# Gráfica 2: Heatmap del cm_agregado con celda de menor confusión (no cero) resaltada
plot_confusion_with_highlight(cm_agregado, categorias, min_indices, 
                              title="Matriz de Confusión Agregada\n(Menor Confusión Resaltada)", edgecolor='green')

# ----------------------
# Gráficas de matrices de confusión por pares (ya existentes)
pares = [("Anotador-01", emociones_a1, "Anotador-02", emociones_a2),
         ("Anotador-01", emociones_a1, "Anotador-03", emociones_a3),
         ("Anotador-02", emociones_a2, "Anotador-03", emociones_a3)]

for p1, emo1, p2, emo2 in pares:
    cm = confusion_matrix(emo1, emo2, labels=categorias)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                xticklabels=categorias, yticklabels=categorias)
    plt.title(f"Matriz de Confusión: {p1} vs {p2}")
    plt.xlabel(p2)
    plt.ylabel(p1)
    plt.show()
