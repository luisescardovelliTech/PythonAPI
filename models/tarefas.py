from db import db

class Tarefas(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo = db.Column(db.String(50))
    descricao = db.Column(db.String(200))
    completa = db.Column(db.Boolean)

    def as_dict(self):
        return {
            'id': str(self.id),
            'titulo': self.titulo,
            'descricao': self.descricao,
            'completa': self.completa
        }

