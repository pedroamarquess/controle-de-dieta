
class Usuario():
    def __init__(self, **kwargs):
        self.nome = kwargs["nome"]
        self.idade = kwargs["idade"]
        self.sexo = kwargs["sexo"]
        self.peso = kwargs["peso"]
        self.altura = kwargs["altura"]
        self.objetivo = kwargs["objetivo"]
        self.__senha = kwargs["senha_acesso"]
        self.fator_atividade = self.calcular_fator_atividade(kwargs["fator_de_atividade"])
        self.tmb = self._calcular_tmb()
        self.get = self._calcular_get()
    
    @property
    def get_senha(self):
        return self.__senha
    
    def calcular_fator_atividade(self, nota):
        dict_notas = {
            1:1.2,
            2:1.375,
            3:1.55,
            4:1.725,
            5:1.9
        }
        return dict_notas[nota]

    
    def _calcular_tmb(self):
        #88,36 + (13,4 × peso em kg) + (4,8 × altura em cm) – (5,7 × idade em anos).
        if self.sexo == "m":
            tmb = 88.36 + (13.4 * self.peso) + (4.8 * self.altura * 100) - (5.7 * self.idade)
            return tmb
        
        #447,6 + (9,2 × peso em kg) + (3,1 × altura em cm) – (4,3 × idade em anos)
        elif self.sexo == "f":
            tmb = 447.6 + (9.2 * self.peso) + (3.1 * self.altura * 100) - (5.7 * self.idade)
            return tmb
    
    def _calcular_get(self):
        get = self.tmb * self.fator_atividade
        return get

class UsuarioPerdaPeso(Usuario):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.meta = self.get - 1000

class UsuarioGanhoMassa(Usuario):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.meta = self.get + 1000

class UsuarioManutencao(Usuario):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.meta = self.get 

    