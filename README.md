# Análisis de Ventas y Persistencia en Parquet (`analisis_ventas`)

Solución modular en Python diseñada para automatizar la ingesta, validación, cálculo de indicadores comerciales y exportación eficiente de datos de ventas desde formato CSV hacia Apache Parquet[cite: 60].

## Problema y objetivo
Una empresa necesita procesar su registro de ventas (`ventas.csv`) para validar la integridad de la información, obtener métricas clave de facturación y unidades por categoría, permitir consultas interactivas y almacenar los datos limpios en un formato columnar optimizado (`ventas_procesadas.parquet`) para su posterior análisis[cite: 60].

## Arquitectura y flujo de datos
El proyecto separa responsabilidades en un orquestador principal y dos módulos reutilizables para facilitar el mantenimiento y la escalabilidad:

1. **`lectura.py` (Ingesta y validación):** Carga `ventas.csv` mediante `pandas`, verifica que existan todas las columnas obligatorias (`fecha`, `producto`, `categoria`, `unidades`, `precio_unitario`) y gestiona excepciones de lectura o formato (`FileNotFoundError`, `ValueError`). También incorpora la lectura de archivos `.parquet` para verificar la persistencia[cite: 56, 60].
2. **`calculos.py` (Lógica de negocio y persistencia):** Calcula el importe por línea de venta (`unidades * precio_unitario`), agrega el importe total, las unidades vendidas y el desglose por categoría mediante estructuras de datos nativas de Python (listas y diccionarios), filtra ventas por categoría de forma insensible a mayúsculas y exporta el DataFrame resultante a `ventas_procesadas.parquet`[cite: 57, 60].
3. **`main.py` (Orquestación):** Gestiona las rutas de forma dinámica con `pathlib`, coordina el flujo completo entre `lectura` y `calculos`, lanza la consulta interactiva por consola y valida que el fichero Parquet guardado pueda recuperarse correctamente[cite: 58, 60].

## Estructura del repositorio
```text
└── análisis_ventas-2/
    ├── main.py                        # Orquestador principal del flujo ETL
    ├── lectura.py                     # Módulo de lectura y validación de esquemas (CSV / Parquet)
    ├── calculos.py                    # Módulo de cálculo de KPIs, filtrado y exportación
    └── datos/
        ├── ventas.csv                 # Dataset de entrada
        └── ventas_procesadas.parquet  # Dataset procesado en formato columnar[cite: 56, 57, 58, 59, 63]
