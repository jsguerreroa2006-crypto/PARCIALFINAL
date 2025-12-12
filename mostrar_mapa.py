import matplotlib.pyplot as plt

def mostrar_mapa(gdf):

   ax = gdf.geometry.plot()

   ax.set_facecolor("red")

   plt.title("Mapa de Barrios legalizados")
   plt.ylabel("Latitud")
   plt.show()
    