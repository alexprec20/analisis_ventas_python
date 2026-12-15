import pandas as pd

def procesar_datos_ventas(df):
    df['importe'] = df['unidades'] * df['precio_unitario']
    return df
def obtener_resumen_ventas(df):
    total_importe = 0.0
    total_unidades = 0
    ventas_por_categoria = {}
    registros = df.to_dict(orient='records')
    for fila in registros:
        importe_venta = fila['importe']
        unidades_venta = fila['unidades']
        cat = fila['categoria']
        total_importe += importe_venta
        total_unidades += unidades_venta
        if cat in ventas_por_categoria:
            ventas_por_categoria[cat] += importe_venta
        else:
            ventas_por_categoria[cat] = importe_venta
    return {
        'total_importe': total_importe,
        'total_unidades': total_unidades,
        'ventas_por_categoria': ventas_por_categoria
        }
def consultar_por_categoria(df, categoria_usuario):
    filtro = df[df['categoria'].str.lower() == categoria_usuario.lower()]
    return filtro
def guardar_en_parquet(df, ruta_parquet):
    try:
        df.to_parquet(ruta_parquet, index=False)
        return True
    except Exception as e:
        print(f"Error al guardar el archivo: {e}")
        return False