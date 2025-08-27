from odoo import models, fields, api
from ortools.sat.python import cp_model


class DecoupeMatiere(models.Model):
    _name = 'cutopt.optim'
    _description = 'Découpe de matière première'

    name = fields.Char(string="Nom")
    material = fields.Char(string="Matériau")
    largeur_plaque = fields.Integer(string="Largeur de la plaque", required=False)
    hauteur_plaque = fields.Integer(string="Hauteur de la plaque", required=False)
    resultat = fields.Text(string="Résultat", readonly=True)

    piece_ids = fields.One2many('cutopt.decoupe_matiere_piece', 'decoupe_id', string="Pièces")

    def lancer_decoupe(self):
        """Launch the material cutting optimization."""
        for rec in self:
            if not rec.largeur_plaque or not rec.hauteur_plaque:
                rec.resultat = "Dimensions de la plaque non spécifiées."
                continue

            all_pieces = self._get_all_pieces(rec)
            if not all_pieces:
                rec.resultat = "Aucune pièce à découper."
                continue

            model, variables = self._create_model(rec.largeur_plaque, rec.hauteur_plaque, all_pieces)
            self._solve_model(model, variables, rec, all_pieces)

    def _get_all_pieces(self, rec):
        """Retrieve all pieces to be cut."""
        all_pieces = []
        for piece in rec.piece_ids:
            all_pieces.extend([(piece.largeur, piece.hauteur)] * piece.quantite)
        return all_pieces

    def _create_model(self, largeur_plaque, hauteur_plaque, all_pieces):
        """Create the CP-SAT model and variables."""
        model = cp_model.CpModel()
        x_starts, y_starts, x_ends, y_ends = [], [], [], []
        x_intervals, y_intervals = [], []

        for i, (l, h) in enumerate(all_pieces):
            x_start = model.NewIntVar(0, largeur_plaque - l, f'x_start_{i}')
            y_start = model.NewIntVar(0, hauteur_plaque - h, f'y_start_{i}')
            x_end = model.NewIntVar(l, largeur_plaque, f'x_end_{i}')
            y_end = model.NewIntVar(h, hauteur_plaque, f'y_end_{i}')

            model.Add(x_end == x_start + l)
            model.Add(y_end == y_start + h)

            x_interval = model.NewIntervalVar(x_start, l, x_end, f'x_interval_{i}')
            y_interval = model.NewIntervalVar(y_start, h, y_end, f'y_interval_{i}')

            x_starts.append(x_start)
            y_starts.append(y_start)
            x_ends.append(x_end)
            y_ends.append(y_end)
            x_intervals.append(x_interval)
            y_intervals.append(y_interval)

        model.AddNoOverlap2D(x_intervals, y_intervals)

        max_x_end = model.NewIntVar(0, largeur_plaque, 'max_x_end')
        model.AddMaxEquality(max_x_end, x_ends)
        model.Minimize(max_x_end)

        variables = {
            'x_starts': x_starts,
            'y_starts': y_starts,
            'x_ends': x_ends,
            'y_ends': y_ends,
            'max_x_end': max_x_end
        }
        return model, variables

    def _solve_model(self, model, variables, rec, all_pieces):
        """Solve the CP-SAT model and update the result."""
        solver = cp_model.CpSolver()
        status = solver.Solve(model)

        if status in [cp_model.OPTIMAL, cp_model.FEASIBLE]:
            rec.resultat = self._format_solution(solver, variables, all_pieces, status)
        else:
            rec.resultat = "Aucune solution trouvée."

    def _format_solution(self, solver, variables, all_pieces, status):
        """Format the solution into a readable string."""
        lines = [f"Statut : {'OPTIMAL' if status == cp_model.OPTIMAL else 'FEASIBLE'}"]
        lines.append(f"Largeur utilisée : {solver.Value(variables['max_x_end'])}")
        for i, (l, h) in enumerate(all_pieces):
            x = solver.Value(variables['x_starts'][i])
            y = solver.Value(variables['y_starts'][i])
            lines.append(f"🔹 Pièce {i} ({l}x{h}) → x = {x}, y = {y}")
        return "\n".join(lines)


class DecoupeMatierePiece(models.Model):
    _name = 'cutopt.decoupe_matiere_piece'
    _description = 'Pièce à découper'
    
    name = fields.Char(string="Nom")
    material = fields.Char(string="Matériau")
    decoupe_id = fields.Many2one('cutopt.optim', string="Découpe", required=True, ondelete='cascade')
    largeur = fields.Integer(string="Largeur", required=True)
    hauteur = fields.Integer(string="Hauteur", required=True)
    quantite = fields.Integer(string="Quantité", required=True)

