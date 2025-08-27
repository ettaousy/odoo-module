import math
import matplotlib.pyplot as plt

# === PARAMÈTRES ===
n_sommets = 6     # nombre de côtés (ex: 6 = hexagone)
rayon = 30        # rayon en mm
feedrate = 1000   # vitesse d'avance pour le G-code
nom_fichier = "polygone.gcode"

# === ÉTAPE 1 : Calculer les sommets ===
points = []
for i in range(n_sommets):
    angle = 2 * math.pi * i / n_sommets
    x = rayon * math.cos(angle)
    y = rayon * math.sin(angle)
    points.append((x, y))

# === ÉTAPE 2 : Afficher les coordonnées ===
print("Coordonnées des sommets :")
for i, (x, y) in enumerate(points):
    print(f"Point {i+1}: X={x:.2f} mm, Y={y:.2f} mm")

# === ÉTAPE 3 : Afficher la forme avec matplotlib ===
points.append(points[0])  # pour fermer le polygone
x_vals = [p[0] for p in points]
y_vals = [p[1] for p in points]

plt.plot(x_vals, y_vals, marker='o', linestyle='-')
plt.title(f"Polygone à {n_sommets} côtés - Rayon {rayon} mm")
plt.axis("equal")
plt.grid(True)
plt.show()

# === ÉTAPE 4 : Générer le G-code ===
with open(nom_fichier, "w") as f:
    f.write("G21 ; unités en millimètres\n")
    f.write("G90 ; positionnement absolu\n")
    f.write(f"G1 F{feedrate}\n")

    # Aller au premier point
    x0, y0 = points[0]
    f.write(f"G0 X{x0:.3f} Y{y0:.3f}\n")

    # Tracer chaque côté
    for x, y in points[1:]:
        f.write(f"G1 X{x:.3f} Y{y:.3f}\n")

    f.write("M2 ; fin du programme\n")

print(f"\n✅ Fichier G-code généré : {nom_fichier}")
