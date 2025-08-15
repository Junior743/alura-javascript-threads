import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Criar a figura
fig, ax = plt.subplots(figsize=(10, 6))

# Elementos da linha do tempo
elements = [
    ("Call Stack", "console.log('A')", 0),
    ("Call Stack", "console.log('D')", 1),
    ("Microtask Queue", "Promise.then(() => console.log('C'))", 2),
    ("Task Queue", "setTimeout(() => console.log('B'), 0)", 3),
    ("Call Stack", "console.log('C')", 4),
    ("Call Stack", "console.log('B')", 5),
]

# Cores para diferenciar as filas
colors = {
    "Call Stack": "skyblue",
    "Microtask Queue": "orange",
    "Task Queue": "lightgreen"
}

# Adicionar os elementos à linha do tempo
for label, desc, ypos in elements:
    ax.barh(ypos, 1, left=0, height=0.5, color=colors[label])
    ax.text(0.05, ypos, f"{desc} [{label}]", va='center', ha='left', fontsize=9)

# Ajustes de gráfico
ax.set_xlim(0, 1.2)
ax.set_ylim(-0.5, len(elements) - 0.5)
ax.set_xticks([])
ax.set_yticks([])
ax.set_title("Visualização do Event Loop em JavaScript", fontsize=14)

# Legenda
legend_patches = [mpatches.Patch(color=color, label=label) for label, color in colors.items()]
ax.legend(handles=legend_patches, loc='lower right')

plt.tight_layout()
plt.show()

