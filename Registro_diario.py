

class RegistroDiario:
    def __init__(self, usuario, alimentos):
        self.usuario = usuario          # objeto Usuario
        self.alimentos = alimentos      # lista de objetos Alimentos

    def resumo_total(self):
        total_calorias    = sum(a.cal_porcao    for a in self.alimentos)
        total_proteina    = sum(a.proteina      for a in self.alimentos)
        total_carboidrato = sum(a.carboidrato   for a in self.alimentos)
        total_gordura     = sum(a.gordura       for a in self.alimentos)
        saldo             = self.usuario.meta - total_calorias

        print(f"\n{'═'*45}")
        print(f"  📋 REGISTRO DIÁRIO — {self.usuario.nome.upper()}")
        print(f"{'═'*45}")
        print(f"  Objetivo : {self.usuario.objetivo.capitalize()}")
        print(f"  TMB      : {self.usuario.tmb:.1f} kcal")
        print(f"  GET      : {self.usuario.get:.1f} kcal")
        print(f"  Meta     : {self.usuario.meta:.1f} kcal")
        print(f"{'─'*45}")

        print(f"\n  🍽  ALIMENTOS CONSUMIDOS\n")
        for alimento in self.alimentos:
            print(f"  • {alimento.nome_alimento} ({alimento.quantidade_gramas}g)")
            print(f"    Calorias    : {alimento.cal_porcao:.1f} kcal")
            print(f"    Proteína    : {alimento.proteina:.1f}g")
            print(f"    Carboidrato : {alimento.carboidrato:.1f}g")
            print(f"    Gordura     : {alimento.gordura:.1f}g")
            print()

        print(f"{'─'*45}")
        print(f"  📊 TOTAL DO DIA")
        print(f"{'─'*45}")
        print(f"  Calorias    : {total_calorias:.1f} kcal")
        print(f"  Proteína    : {total_proteina:.1f}g")
        print(f"  Carboidrato : {total_carboidrato:.1f}g")
        print(f"  Gordura     : {total_gordura:.1f}g")
        print(f"{'─'*45}")

        if saldo >= 0:
            print(f"  ✅ Saldo     : {saldo:.1f} kcal abaixo da meta")
        else:
            print(f"  ⚠️  Saldo     : {abs(saldo):.1f} kcal acima da meta")

        print(f"{'═'*45}\n")