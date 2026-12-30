from pathlib import Path

import pandas as pd
import geopandas as gpd


# ============================================================
# CONFIGURACIÓN
# ============================================================

PROJECT_DIR = Path.home() / "proyecto_vayven"

VAYVEN_DIR = PROJECT_DIR / "data" / "raw" / "vayven"
INEGI_DIR = PROJECT_DIR / "data" / "raw" / "inegi"

OUTPUT_DIR = PROJECT_DIR / "outputs" / "tables"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# FUNCIONES AUXILIARES
# ============================================================

def encabezado(texto):
    print("\n" + "=" * 70)
    print(texto)
    print("=" * 70)


def revisar_geodataframe(gdf, nombre):
    encabezado(f"AUDITORÍA: {nombre}")

    print(f"Filas: {len(gdf):,}")
    print(f"Columnas: {len(gdf.columns):,}")

    print("\nColumnas:")
    for columna in gdf.columns:
        print(f"  - {columna}")

    print("\nCRS:")
    print(gdf.crs)

    print("\nTipos geométricos:")
    print(gdf.geometry.geom_type.value_counts())

    print("\nValores nulos:")
    print(gdf.isna().sum())

    print("\nPrimeros registros:")
    print(gdf.head())


# ============================================================
# 1. PARADAS VA Y VEN
# ============================================================

encabezado("1. PARADAS VA Y VEN")

archivo_paradas = VAYVEN_DIR / "v_paradas_vayven_color.shp"

paradas = gpd.read_file(archivo_paradas)

revisar_geodataframe(paradas, "PARADAS VA Y VEN")


# ============================================================
# 2. RUTAS Y PARADAS
# ============================================================

encabezado("2. DISTRIBUCIÓN DE PARADAS POR RUTA")

paradas_por_ruta = (
    paradas
    .groupby("num_ruta", dropna=False)
    .size()
    .reset_index(name="n_paradas")
    .sort_values("num_ruta")
)

print(paradas_por_ruta.to_string(index=False))

paradas_por_ruta.to_csv(
    OUTPUT_DIR / "paradas_por_ruta.csv",
    index=False,
    encoding="utf-8-sig"
)


# ============================================================
# 3. RUTAS ÚNICAS
# ============================================================

encabezado("3. RUTAS ÚNICAS")

rutas = (
    paradas[
        ["num_ruta", "nom_ruta"]
    ]
    .drop_duplicates()
    .sort_values("num_ruta")
)

print(rutas.to_string(index=False))

rutas.to_csv(
    OUTPUT_DIR / "rutas_unicas.csv",
    index=False,
    encoding="utf-8-sig"
)


# ============================================================
# 4. AGEB URBANAS
# ============================================================

encabezado("4. AGEB URBANAS DE YUCATÁN")

archivo_ageb = VAYVEN_DIR / "31a.shp"

ageb = gpd.read_file(archivo_ageb)

revisar_geodataframe(ageb, "AGEB URBANAS")


# ============================================================
# 5. CSV DEL CENSO 2020
# ============================================================

encabezado("5. CENSO 2020")

archivo_censo = (
    INEGI_DIR /
    "conjunto_de_datos_ageb_urbana_31_cpv2020.csv"
)

censo = pd.read_csv(
    archivo_censo,
    encoding="utf-8"
)

print(f"Filas: {len(censo):,}")
print(f"Columnas: {len(censo.columns):,}")

print("\nColumnas:")
for columna in censo.columns:
    print(f"  - {columna}")


# ============================================================
# 6. VARIABLES CLAVE
# ============================================================

encabezado("6. VARIABLES CLAVE DEL CENSO")

variables_clave = [
    "ENTIDAD",
    "NOM_ENT",
    "MUN",
    "NOM_MUN",
    "LOC",
    "NOM_LOC",
    "AGEB",
    "MZA",
    "POBTOT",
]

variables_disponibles = [
    v for v in variables_clave
    if v in censo.columns
]

print("\nVariables disponibles:")

for variable in variables_disponibles:
    print(f"  ✓ {variable}")


print("\nVariables faltantes:")

for variable in variables_clave:
    if variable not in censo.columns:
        print(f"  ✗ {variable}")


# ============================================================
# 7. MUNICIPIOS
# ============================================================

encabezado("7. MUNICIPIOS")

municipios = (
    censo
    .groupby(["MUN", "NOM_MUN"], dropna=False)
    .agg(
        registros=("MUN", "size"),
        poblacion=("POBTOT", "sum")
    )
    .reset_index()
    .sort_values("poblacion", ascending=False)
)

print(municipios.to_string(index=False))

municipios.to_csv(
    OUTPUT_DIR / "municipios_censo.csv",
    index=False,
    encoding="utf-8-sig"
)


# ============================================================
# 8. LOCALIDADES
# ============================================================

encabezado("8. LOCALIDADES")

localidades = (
    censo
    .groupby(
        ["MUN", "NOM_MUN", "LOC", "NOM_LOC"],
        dropna=False
    )
    .agg(
        registros=("LOC", "size"),
        poblacion=("POBTOT", "sum")
    )
    .reset_index()
    .sort_values("poblacion", ascending=False)
)

print(localidades.head(30).to_string(index=False))

localidades.to_csv(
    OUTPUT_DIR / "localidades_censo.csv",
    index=False,
    encoding="utf-8-sig"
)


# ============================================================
# 9. ESTRUCTURA AGEB-MANZANA
# ============================================================

encabezado("9. ESTRUCTURA AGEB-MANZANA")

print(
    "Número de AGEB en el CSV:",
    censo["AGEB"].nunique()
)

print(
    "Número de manzanas:",
    censo["MZA"].nunique()
)

print(
    "Población total registrada:",
    censo["POBTOT"].sum()
)


# ============================================================
# 10. COBERTURA DE CAMPOS
# ============================================================

encabezado("10. CALIDAD DE VARIABLES CLAVE")

calidad = pd.DataFrame({
    "variable": variables_disponibles,
    "nulos": [
        censo[v].isna().sum()
        for v in variables_disponibles
    ],
    "no_nulos": [
        censo[v].notna().sum()
        for v in variables_disponibles
    ]
})

calidad["porcentaje_nulos"] = (
    calidad["nulos"] / len(censo) * 100
)

print(calidad.to_string(index=False))

calidad.to_csv(
    OUTPUT_DIR / "calidad_variables_clave.csv",
    index=False,
    encoding="utf-8-sig"
)


# ============================================================
# 11. RESUMEN FINAL
# ============================================================

encabezado("AUDITORÍA TERMINADA")

print(f"Paradas Va y Ven: {len(paradas):,}")
print(f"AGEB urbanas: {len(ageb):,}")
print(f"Registros Censo: {len(censo):,}")
print(f"Variables Censo: {len(censo.columns):,}")
print(f"AGEB en Censo: {censo['AGEB'].nunique():,}")
print(f"Manzanas en Censo: {censo['MZA'].nunique():,}")
print(f"Población registrada: {censo['POBTOT'].sum():,.0f}")

print("\nArchivos generados en:")
print(OUTPUT_DIR)