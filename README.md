# Análisis de ventas con Python

Programa en Python para leer un registro de ventas en CSV, calcular indicadores básicos (importe total, unidades y ventas por categoría) y guardar los resultados procesados en formato Parquet.

## Archivos del proyecto
- `lectura.py`: lectura de archivos CSV y Parquet y validación de columnas.
- `calculos.py`: cálculo de importes, resumen por categorías, filtrado y guardado en Parquet.
- `main.py`: ejecución principal y consulta interactiva por consola.
- `datos/`: carpeta con el fichero original (`ventas.csv`) y el procesado (`ventas_procesadas.parquet`).

## Requisitos
- Python 3
- `pandas` y `pyarrow`
