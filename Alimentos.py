

class Alimentos():
    def __init__(self,**kwargs):
        self.nome_alimento = kwargs["nome"].capitalize()
        self.quantidade_gramas = kwargs["quantidade"]
        self.cal_porcao = kwargs["cal_porcao"]
        self.usuario = kwargs["usuario"]
        self.proteina = kwargs["proteina"]
        self.carboidrato = kwargs["carboidrato"]
        self.gordura = kwargs["gordura"]
    
