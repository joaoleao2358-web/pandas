import numpy as np

temperaturas = np.array([22, 25, 19, 30, 28, 21])

media = temperaturas.mean()
print("Média:", media)

acima_media = temperaturas[temperaturas > media]
print("Acima da média:", acima_media)

fahrenheit = temperaturas * 9/5 + 32
print("Em Fahrenheit:", fahrenheit)