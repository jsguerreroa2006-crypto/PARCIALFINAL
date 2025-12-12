import geopandas as gpd

from cargar_archivo import cargar_archivo

from mostar_info import mostrar_info

from mostrar_mapa import mostrar_mapa

from mostrar_datos import mostrar_datos

my_gdf = cargar_archivo("barriolegalizado.json")

#Mostrar informacion del geodataframe

mostrar_info(my_gdf)

# crear una funcion para mostrar el mapa de la geoserie del geodataframe

gdf = cargar_archivo("barriolegalizado.json")

mostrar_mapa(gdf)

#Trabajar con datos del geodataframe
mostrar_datos(my_gdf)

print(my_gdf["CODIGO_LOCALIDAD"].unique())

mostrar_datos(my_gdf, "18")

