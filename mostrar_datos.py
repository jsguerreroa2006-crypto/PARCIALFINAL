def mostrar_datos(gdf, localidad= None):

    columnas = ["NOMBRE","CODIGO_LOCALIDAD"]
    filtrado = gdf[columnas]

    if localidad is not None:
        filtrado = filtrado[filtrado["CODIGO_LOCALIDAD"] == localidad]
        filtrado.to_csv("barrios_localidad.csv", index=False)
        print("CSV generado para la localidad", localidad)
    else:
        filtrado.to_csv("barrios_todas_localidades.csv", index=False)
        print("CSV generado con todas las localidades")

    print(filtrado.head())

#Si el usuario indica el nombre de la localidad cuando llama la funcion se
#debe generar un archivo CSV con los barrios de solo la localidad definida
#Si no especifica la localidad entonces se genera un archivo CSV de todas las localidades.