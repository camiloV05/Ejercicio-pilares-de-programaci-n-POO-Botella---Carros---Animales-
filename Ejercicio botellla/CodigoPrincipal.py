from BotellaPlastica import BotellaPlastica
from BotellaDeVidrio import BotellaDeVidrio

# Codigo principal
print("=== BOTELLA PLÁSTICA ===")
botella1 = BotellaPlastica("750 ml")
botella1.contener_liquidos()
botella1.facilitar_vertido()
botella1.cierre_hermetico()
botella1.transporte()
botella1.manejo()
botella1.compatibilidad_bebidas()
botella1.reutilizacion()
botella1.transparencia()

print("\n=== BOTELLA DE VIDRIO ===")
botella2 = BotellaDeVidrio("1000 ml")
botella2.contener_liquidos()
botella2.facilitar_vertido()
botella2.cierre_hermetico()
botella2.transporte()
botella2.manejo()
botella2.compatibilidad_bebidas()
botella2.reutilizacion()
botella2.transparencia()