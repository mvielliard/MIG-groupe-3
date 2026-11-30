import pandas as pd
import matplotlib.pyplot as plt
from traitement_fissuration_50g import df_50g
from traitement_fissuration_100g import df_100g
from traitement_fissuration_200g import df_200g
from traitement_fissuration_300g import df_300g
from traitement_fissuration_500g import df_500g

p_fissure = pd.DataFrame([
[df_50g.loc[0,"Probabilité de fissure"], 50],
[df_100g.loc[0,"Probabilité de fissure"], 100],
[df_200g.loc[0,"Pfissure"], 200],
[df_300g.loc[0,"Pfissure"],300],
[df_500g.loc[0,"Pfissure"], 500],
],
columns = ['Pfissure','Force'])
p_fissure = p_fissure.set_index('Force')
print(p_fissure)
plt.plot(p_fissure)
plt.show()