import pandas as pd 
import matplotlib.pyplot as plt

sans_eau = pd.read_csv('Data\\verre-sans-eau.csv', delimiter = ';', decimal = ',',index_col = 'Temps')
sous_eau = pd.read_csv('Data\\verre-sous-eau.csv', delimiter = ';', decimal = ',', index_col = 'Temps')
sans_eau = sans_eau*-1
sans_eau = sans_eau.loc[10:30,:]
sous_eau = sous_eau*-1
plt.plot(sous_eau['Force_50N_[N]'])
plt.plot(sans_eau['Force_50N_[N]'])
N1 = len(sans_eau)
N2 = len(sous_eau)
print(sans_eau['Force_50N_[N]'].std()/(N1**0.5))
print(sous_eau['Force_50N_[N]'].std()/(N2**0.5))

plt.show()