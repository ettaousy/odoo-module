from ortools.sat.python import cp_model

# Déclaration sans valeur réelle
x_bounds = None
y_bounds = None

def minimize(x_bounds):
    model = cp_model.CpModel()
    
    # Utiliser les bornes données
    lower_x, upper_x = x_bounds
    lower_y, upper_y = y_bounds  # y_bounds sera définie en bas
    
    x_var = model.new_int_var(lower_x, upper_x, 'x')
    y_var = model.new_int_var(lower_y, upper_y, 'y')
    
    model.Add(2 * x_var + y_var == 3)
    model.Minimize(x_var)
    
    solver = cp_model.CpSolver()
    status = solver.Solve(model)
    
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(f'x = {solver.Value(x_var)}')
        print(f'y = {solver.Value(y_var)}')
    else:
        print('No solution found.')

# 📍 Définir les vraies valeurs maintenant
x_bounds = (-5, 5)
y_bounds = (-5, 5)

# Appel
minimize(x_bounds)

