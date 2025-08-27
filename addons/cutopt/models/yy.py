from ortools.sat.python import cp_model

def minimize(x_bounds, y_bounds):
    """Minimize the value of x under given constraints."""
    model = cp_model.CpModel()
    
    # Extract bounds
    lower_x, upper_x = x_bounds
    lower_y, upper_y = y_bounds
    
    # Define variables
    x_var = model.NewIntVar(lower_x, upper_x, 'x')
    y_var = model.NewIntVar(lower_y, upper_y, 'y')
    
    # Add constraints
    model.Add(2 * x_var + y_var == 3)
    
    # Define objective
    model.Minimize(x_var)
    
    # Solve the model
    solver = cp_model.CpSolver()
    status = solver.Solve(model)
    
    # Display results
    if status in [cp_model.OPTIMAL, cp_model.FEASIBLE]:
        print(f'✅ Solution found:')
        print(f'  x = {solver.Value(x_var)}')
        print(f'  y = {solver.Value(y_var)}')
    else:
        print('❌ No solution found.')

if __name__ == "__main__":
    # Define bounds
    x_bounds = (-5, 5)
    y_bounds = (-5, 5)
    
    # Call the minimize function
    minimize(x_bounds, y_bounds)