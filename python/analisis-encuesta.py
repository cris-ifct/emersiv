import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Configuración inicial
sns.set(style="whitegrid")
plt.rcParams['font.family'] = 'DejaVu Sans'
colors = ['#2E86C1', '#17A589', '#D4AC0D', '#CB4335']

# ------------------------------------------
# 1. Gráfico de Barras: Dispositivos vs Problemas
# ------------------------------------------
dispositivos = ['Smartphone', 'Tablet', 'Computadora', 'E-reader']
usuarios = [8, 7, 6, 4]
problemas = [2, 1, 0, 3]

plt.figure(figsize=(10,6))
ax = sns.barplot(x=dispositivos, y=problemas, palette=colors[:4])
plt.title('Problemas Técnicos por Dispositivo', fontsize=14, pad=20)
plt.xlabel('Dispositivo', fontsize=12)
plt.ylabel('Usuarios con Problemas', fontsize=12)

# Añadir porcentajes
for i, (u, p) in enumerate(zip(usuarios, problemas)):
    ax.text(i, p+0.1, f"{p/u*100:.0f}%", ha='center', fontsize=10)

plt.savefig('dispositivos_vs_problemas.png', dpi=300, bbox_inches='tight')
plt.show()

# ------------------------------------------
# 2. Gráfico Circular: Valoración del Audio
# ------------------------------------------
valoraciones = ['⭐⭐⭐⭐⭐ (68%)', '⭐⭐⭐⭐ (20%)', '⭐⭐⭐ (12%)']
sizes = [68, 20, 12]
explode = (0.1, 0, 0)

plt.figure(figsize=(8,8))
plt.pie(sizes, explode=explode, labels=valoraciones, colors=colors[:3],
        autopct='%1.1f%%', startangle=90, textprops={'fontsize':12})
plt.title('Valoración del Audio Inmersivo', fontsize=14, pad=20)
plt.savefig('valoracion_audio.png', dpi=300, bbox_inches='tight')
plt.show()

# ------------------------------------------
# 3. Tabla Comparativa (Heatmap)
# ------------------------------------------
momentos = ['Emocionales', 'Ambientes', 'Acción', 'Diálogos']
elementos = ['Sonidos ambientales', 'Efectos específicos']
data = [
    [64, 36],
    [60, 40],
    [16, 4],
    [12, 0]
]

df = pd.DataFrame(data, index=momentos, columns=elementos)

plt.figure(figsize=(10,6))
sns.heatmap(df, annot=True, fmt="d", cmap="Blues", linewidths=.5, 
            annot_kws={"size":12}, cbar_kws={'label': '% de usuarios'})
plt.title('Impacto de Elementos de Audio por Momento Narrativo', fontsize=14, pad=20)
plt.xlabel('Elementos de Audio', fontsize=12)
plt.ylabel('Momento Narrativo', fontsize=12)
plt.xticks(rotation=15)
plt.savefig('heatmap_momentos_audio.png', dpi=300, bbox_inches='tight')
plt.show()

# ------------------------------------------
# 4. Gráfico de Líneas: Recomendaciones
# ------------------------------------------
# Asumiendo distribución basada en el promedio 7.7
calificaciones = [7, 8, 9, 10]
usuarios_calif = [9, 7, 4, 5]  # Distribución aproximada

plt.figure(figsize=(10,6))
sns.lineplot(x=calificaciones, y=usuarios_calif, marker='o', 
             color=colors[0], linewidth=2.5, markersize=10)
plt.title('Distribución de Calificaciones (Promedio: 7.7/10)', fontsize=14, pad=20)
plt.xlabel('Puntuación (1-10)', fontsize=12)
plt.ylabel('N° de Usuarios', fontsize=12)
plt.ylim(0, 10)
plt.grid(True, alpha=0.3)
plt.savefig('distribucion_calificaciones.png', dpi=300, bbox_inches='tight')
plt.show()

# ------------------------------------------
# 5. Cruce: E-readers vs Problemas (Gráfico de Donut)
# ------------------------------------------
labels = ['Con problemas (75%)', 'Sin problemas (25%)']
sizes = [3, 1]

plt.figure(figsize=(8,8))
plt.pie(sizes, labels=labels, colors=[colors[3], colors[0]], 
        autopct='%1.1f%%', startangle=90, wedgeprops=dict(width=0.4))
plt.title('Usuarios de E-readers que Reportaron Problemas', fontsize=14, pad=20)
plt.savefig('ereaders_problemas.png', dpi=300, bbox_inches='tight')
plt.show()