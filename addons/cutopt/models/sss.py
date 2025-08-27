from shapely.geometry import Polygon, LineString
from shapely.ops import split

def saisir_polygone():
    points = []
    print("Entrez les sommets du polygone (x y). Tapez 'stop' pour terminer.")
    while True:
        inp = input("Sommet (x y) : ")
        if inp.lower() == 'stop':
            if len(points) >= 3:
                break
            else:
                print("Un polygone doit avoir au moins 3 sommets.")
                continue
        try:
            x, y = map(float, inp.split())
            points.append((x, y))
        except ValueError:
            print("Entrée invalide. Format attendu : x y")
    
    return Polygon(points)

def saisir_ligne_decoupe():
    print("\nDéfinissez une ligne de découpe (deux points).")
    p1 = input("Point 1 (x y) : ")
    p2 = input("Point 2 (x y) : ")
    try:
        x1, y1 = map(float, p1.split())
        x2, y2 = map(float, p2.split())
        return LineString([(x1, y1), (x2, y2)])
    except ValueError:
        print("Entrée invalide. Utilisation d'une ligne par défaut.")
        return LineString([(0, 0), (10, 10)])

def main():
    polygone = saisir_polygone()
    ligne = saisir_ligne_decoupe()

    if not polygone.is_valid:
        print("Le polygone saisi est invalide.")
        return

    # Découpe
    try:
        result = split(polygone, ligne)
        print(f"\nLe polygone a été découpé en {len(result.geoms)} partie(s).")
        for i, geom in enumerate(result.geoms):
            print(f"Partie {i + 1} : {list(geom.exterior.coords)}")
    except Exception as e:
        print("Erreur lors de la découpe :", e)

if __name__ == "__main__":
    main()
