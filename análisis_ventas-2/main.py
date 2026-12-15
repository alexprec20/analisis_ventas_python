from pathlib import Path
from lectura import leer_ventas, leer_parquet
from calculos import (procesar_datos_ventas, obtener_resumen_ventas, consultar_por_categoria, guardar_en_parquet)

def ejecutar_programa():
    base_dir = Path(__file__).parent / "datos"
    ruta_csv = base_dir / "ventas.csv"
    ruta_parquet = base_dir / "ventas_procesadas.parquet"

    df = leer_ventas(ruta_csv)
    df = procesar_datos_ventas(df)
    resumen = obtener_resumen_ventas(df)
    print("Total de importe vendido:", resumen['total_importe'])
    print("Total de unidades vendidas:", resumen['total_unidades'])
    print("Ventas por categoría:", resumen['ventas_por_categoria'])
    cat_buscar = input("Introduce una categoría para consultar: ")
    ventas_cat = consultar_por_categoria(df, cat_buscar)
    print(ventas_cat)

    guardar_en_parquet (df, ruta_parquet)
    df_recuperado = leer_parquet(ruta_parquet)
    print ("\nDatos recuperados del archivo Parquet:")
    print(df_recuperado.head())

if __name__ == "__main__":
    ejecutar_programa()