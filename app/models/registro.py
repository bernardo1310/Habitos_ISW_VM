class Registro:

    def __init__(self, id=None, habito_id=None, data=None, status=None):
        self.id = id
        self.habito_id = habito_id
        self.data = data
        self.status = status

    def __repr__(self):
        return f"<Registro habito_id={self.habito_id} data={self.data} status={self.status}>"