# Accesibilidad al transporte público Va y Ven en Mérida

Análisis de la accesibilidad territorial de la población de la localidad urbana de Mérida, Yucatán, a las paradas del sistema de transporte público Va y Ven. El proyecto integra datos censales por manzana y ubicaciones de paradas para calcular distancias, estimar cobertura poblacional y generar indicadores, tablas y mapas.

## Resultados principales

La base analizada contiene **15,728 manzanas** y **921,260 habitantes**. La distancia mediana del centroide de una manzana a la parada más cercana es **264.7 m**; la media es **611.8 m**.

| Radio de referencia | Población cubierta | Manzanas cubiertas |
| ---: | ---: | ---: |
| 400 m | 65.4 % | 62.8 % |
| 500 m | 71.7 % | 69.0 % |
| 800 m | 81.8 % | 79.9 % |

Alrededor del **18.2 % de la población** vive en manzanas cuyo centroide se encuentra a más de 800 m de la parada más cercana. Los radios son umbrales de análisis y no representan, por sí mismos, una evaluación de recorridos peatonales.

### Visualizaciones

**Accesibilidad por manzana**

![Mapa de distancia a la parada Va y Ven más cercana](outputs/figures/05_mapa_accesibilidad_manzanas.png)

**Cobertura acumulada de población**

![Cobertura acumulada según distancia a una parada Va y Ven](outputs/figures/06_cobertura_acumulada.png)

También se generaron gráficos de la distribución de distancias, la cobertura a 400, 500 y 800 m, la población por categoría y la relación entre población de manzana y distancia. Se encuentran en [`outputs/figures/`](outputs/figures/).

## Metodología y alcance

1. Se depuran y validan los registros censales y de paradas.
2. Se consolida una base de paradas físicas de Va y Ven a partir de los registros disponibles.
3. Se relacionan las manzanas censales de Mérida con sus geometrías y población.
4. Se calcula la distancia en metros desde el **centroide de cada manzana** hasta la parada más cercana.
5. Se resumen las distancias y la cobertura por población y territorio; también se calculan categorías de accesibilidad e indicadores por AGEB.
6. Se exportan tablas, mapas y gráficos para explorar los resultados.

Las distancias son **euclidianas (en línea recta)**, no distancias por la red peatonal ni tiempos de viaje. Por ello, los resultados describen proximidad espacial y no necesariamente la ruta real, la frecuencia del servicio o la calidad de la conexión.

## Estructura del proyecto

```text
.
├── data/
│   ├── raw/
│   │   ├── inegi/       # Datos del Censo de Población y Vivienda 2020
│   │   └── vayven/      # Registros y capas geográficas originales
│   └── processed/       # Bases depuradas de manzanas y paradas
├── outputs/
│   ├── figures/         # Gráficos del análisis
│   ├── maps/            # Capa geográfica de accesibilidad
│   └── tables/          # Indicadores, resultados y controles de calidad
├── scripts/
│   ├── 02_depuracion.ipynb
│   ├── 03_depuracion.ipynb
│   ├── 03_depuracion_transporte.ipynb
│   ├── 04_accesibilidad.ipynb
│   ├── 05_indicadores.ipynb
│   ├── 06_visualizaciones.ipynb
│   ├── 07_graficos_AED.ipynb
│   └── script.py
└── README.md
```

En `data/raw/vayven/` también se encuentran las capas `31m` (manzanas) y `31a` (AGEB), junto con los archivos auxiliares que componen los shapefiles. No deben separarse sus archivos `.shp`, `.shx`, `.dbf` y `.prj`.

## Requisitos

- Python 3
- Jupyter Notebook
- Paquetes usados en el flujo principal: `pandas`, `numpy`, `geopandas`, `shapely`, `scipy`, `matplotlib` y `seaborn`

Instala las dependencias en un entorno de Python:

```bash
python -m pip install pandas numpy geopandas shapely scipy matplotlib seaborn jupyter
```

El notebook opcional `07_graficos_AED.ipynb` utiliza además `plotnine`, `empiricaldist`, `pyjanitor`, `dcor` y `statsmodels`.

## Ejecución

Abre Jupyter desde la raíz del repositorio:

```bash
cd ruta/al/proyecto_va_y_ven
jupyter notebook
```

Ejecuta los notebooks del flujo principal en este orden:

1. [`02_depuracion.ipynb`](scripts/02_depuracion.ipynb): depura los registros censales y genera la base de manzanas de Mérida.
2. [`03_depuracion_transporte.ipynb`](scripts/03_depuracion_transporte.ipynb): valida los registros de transporte y genera la base depurada de paradas físicas.
3. [`04_accesibilidad.ipynb`](scripts/04_accesibilidad.ipynb): relaciona población, manzanas y paradas; calcula distancias y crea las capas de salida.
4. [`05_indicadores.ipynb`](scripts/05_indicadores.ipynb): produce estadísticas, coberturas e indicadores.
5. [`06_visualizaciones.ipynb`](scripts/06_visualizaciones.ipynb): crea los gráficos en `outputs/figures/`.

`03_depuracion.ipynb` contiene análisis adicionales de depuración y diagnóstico de paradas. `07_graficos_AED.ipynb` es un cuaderno complementario de análisis exploratorio; no es necesario para generar los resultados principales. `scripts/script.py` es un script de auditoría de datos, no el ejecutor integral del flujo.

### Configuración de rutas

Los notebooks y `script.py` definen actualmente la ruta base como `Path.home() / "proyecto_vayven"`. Si el repositorio está en otra ubicación, cambia esa definición en los archivos que vayas a ejecutar. Para usar una ruta portable, puedes definirla como `Path.cwd()` siempre que inicies Jupyter desde la raíz del repositorio.

## Archivos de salida destacados

- `outputs/tables/03_cobertura_400_500_800m.csv`: cobertura de población y manzanas por radio.
- `outputs/tables/04_categorias_accesibilidad.csv`: población y manzanas en los rangos de hasta 400 m, de más de 400 a 800 m y de más de 800 m.
- `outputs/tables/01_estadisticos_distancia.csv`: estadísticos descriptivos de las distancias.
- `outputs/tables/05_correlacion_spearman.csv`: asociación entre población de manzana y distancia.
- `outputs/tables/06_indicadores_por_ageb.csv`: indicadores agregados por AGEB.
- `outputs/tables/09_control_indicadores.csv`: controles de la base de indicadores.
- `outputs/maps/accesibilidad_manzanas_merida.gpkg`: capa geográfica de accesibilidad por manzana.
- `outputs/figures/`: seis figuras del análisis.

Las tablas adicionales de `outputs/tables/` documentan la depuración, las auditorías y los controles intermedios.