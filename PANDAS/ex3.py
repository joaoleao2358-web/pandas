import numpy as np

precos = np.array([19.90, 35.50, 42.00, 8.90, 120.00, 55.00])

precos_com_desconto = precos * 0.85
print("Preços com desconto:", precos_com_desconto)

acima_30 = precos_com_desconto[precos_com_desconto > 30]
print("Acima de 30:", acima_30)

total = precos_com_desconto.sum()
print("Total da compra:", total)