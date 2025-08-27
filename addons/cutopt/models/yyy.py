from ortools.sat.python import cp_model

def minimize_x(x_bounds, y_bounds):
    model = cp_model.CpModel()

    lower_x, upper_x = x_bounds
    lower_y, upper_y = y_bounds

    x = model.NewIntVar(lower_x, upper_x, 'x')
    y = model.NewIntVar(lower_y, upper_y, 'y')

    model.Add(2 * x + y == 3)
    model.Minimize(x)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    # Dictionnaire pour rendre le statut lisible
    status_map = {
        cp_model.OPTIMAL: "OPTIMAL",
        cp_model.FEASIBLE: "FEASIBLE",
        cp_model.INFEASIBLE: "INFEASIBLE",
        cp_model.MODEL_INVALID: "MODEL_INVALID",
        cp_model.UNKNOWN: "UNKNOWN"
    }

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {
            'status': status_map[status],
            'x': solver.Value(x),
            'y': solver.Value(y),
            'objective': solver.ObjectiveValue()
        }
    else:
        return {
            'status': status_map.get(status, "UNKNOWN"),
            'x': None,
            'y': None,
            'objective': None
        }

# ---------------------
# Partie utilisateur
# ---------------------

try:
    print("🧮 Entrez les bornes pour x et y :")
    x_min = int(input("Borne inférieure de x : "))
    x_max = int(input("Borne supérieure de x : "))
    y_min = int(input("Borne inférieure de y : "))
    y_max = int(input("Borne supérieure de y : "))

    if x_min > x_max or y_min > y_max:
        print("⚠️ Les bornes sont invalides : la borne inférieure doit être ≤ à la borne supérieure.")
    else:
        result = minimize_x((x_min, x_max), (y_min, y_max))

        print(f"\n📊 Statut : {result['status']}")
        if result['x'] is not None:
            print(f"✅ Solution trouvée :")
            print(f"   x = {result['x']}")
            print(f"   y = {result['y']}")
            print(f"   Objectif (x minimisé) = {result['objective']}")
        else:
            print("❌ Aucune solution trouvée dans les bornes fournies.")

except ValueError:
    print("❌ Erreur : veuillez entrer uniquement des nombres entiers.")
