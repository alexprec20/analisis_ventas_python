import pandas as pd
def leer_ventas(ruta_csv):
    try:
        df = pd.read_csv(ruta_csv)
        columnas_requeridas = {'fecha', 'producto', 'categoria', 'unidades', 'precio_unitario'}
        if not columnas_requeridas.issubset(df.columns):
            raise ValueError("El archivo CSV no contiene todas las columnas requeridas")
        return df
    except FileNotFoundError:
        print("Error: Archivo no encontrado")
        return None
    except Exception as e:
        print(f"Error al leer el archivo CSV: {e}")
        return None
def leer_parquet(ruta_parquet):
    try:
        return pd.read_parquet(ruta_parquet)
    except FileNotFoundError:
        print("Error: Archivo no encontrado")
        return None