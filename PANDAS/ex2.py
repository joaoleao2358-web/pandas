import numpy as np

notas = np.array([7.5, 6.0, 8.5, 7.0])

media = notas.mean()
print("Média:", media)

print("Maior:", notas.max())
print("Menor:", notas.min())

acima_media = notas[notas > media]
print("Quantidade acima da média:", len(acima_media))

notas_arredondadas = np.round(notas)
print("Notas arredondadas:", notas_arredondadas)