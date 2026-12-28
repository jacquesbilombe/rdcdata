"""Catálogo de fontes e indicadores do MVP (parte já ligada ao pipeline)."""

THEMES = {
    # tema -> nome do banco D1 (database_name em wrangler.jsonc)
    "population": "rdcdata-population",
    "health": "rdcdata-health",
    "economy": "rdcdata-economy",
}

R2_BUCKET = "rdcdata-files"

# --- HDX (CKAN: https://data.humdata.org/api/3/action/package_show?id=...) ---------
HDX_API = "https://data.humdata.org/api/3/action/package_show?id={id}"
HDX_DATASET_PAGE = "https://data.humdata.org/dataset/{id}"

HDX_COD_AB = {
    "id": "cod-ab-cod",
    "resource_name": "cod_admin_boundaries.xlsx",
    "levels": [0, 1, 2],
}
HDX_COD_PS = {
    "id": "cod-ps-cod",
    "resource_name": "cod_admpop_adm1_2020.csv",
    "period": "2020",
    "theme": "population",
    # coluna do CSV -> (código, nome FR, nome EN)
    # F_adulte / F_agee ficam de fora: a fonte não define os limites de idade.
    "columns": {
        "T_TL": ("pop_total", "Population totale", "Total population"),
        "F_TL": ("pop_female", "Population féminine", "Female population"),
        "M_TL": ("pop_male", "Population masculine", "Male population"),
        "T_00_04": ("pop_00_04", "Population âgée de 0 à 4 ans", "Population aged 0-4"),
        "T_05_19": ("pop_05_19", "Population âgée de 5 à 19 ans", "Population aged 5-19"),
    },
    "unit": "persons",
}

# Mapeamento de identificadores de licença do HDX para SPDX.
HDX_LICENSES = {
    "cc-by-igo": ("CC-BY-3.0-IGO", "https://creativecommons.org/licenses/by/3.0/igo/"),
    "cc-by": ("CC-BY-4.0", "https://creativecommons.org/licenses/by/4.0/"),
    "odc-odbl": ("ODbL-1.0", "https://opendatacommons.org/licenses/odbl/1-0/"),
    "cc-by-sa": ("CC-BY-SA-4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
}

# --- Banco Mundial (API v2, WDI = source 2) ------------------------------------------
# Uma única chamada por idioma: /v2/{lang}/country/COD/indicator/A;B;...?source=2
# (máx. 60 indicadores por chamada, segundo a doc "API Basic Call Structures").
WB_DATA_URL = (
    "https://api.worldbank.org/v2/{lang}country/COD/indicator/{codes}"
    "?source=2&format=json&per_page=20000"
)
WB_LICENSE = ("CC-BY-4.0", "https://creativecommons.org/licenses/by/4.0/")
WB_ATTRIBUTION = "The World Bank: World Development Indicators"
WB_LANDING = "https://databank.worldbank.org/source/world-development-indicators"

# código -> (tema, unidade). A API devolve `unit` vazio; a unidade vem do nome oficial.
WB_INDICATORS = {
    "SP.POP.TOTL": ("population", "persons"),
    "SP.POP.GROW": ("population", "% per year"),
    "SP.URB.TOTL.IN.ZS": ("population", "% of total population"),
    "SP.DYN.TFRT.IN": ("population", "births per woman"),
    "SP.DYN.LE00.IN": ("health", "years"),
    "SP.DYN.IMRT.IN": ("health", "per 1,000 live births"),
    "SH.DYN.MORT": ("health", "per 1,000 live births"),
    "SH.STA.MMRT": ("health", "per 100,000 live births"),
    "SH.IMM.MEAS": ("health", "% of children 12-23 months"),
    "NY.GDP.MKTP.CD": ("economy", "current US$"),
    "NY.GDP.PCAP.CD": ("economy", "current US$"),
    "NY.GDP.MKTP.KD.ZG": ("economy", "% per year"),
    "FP.CPI.TOTL.ZG": ("economy", "% per year"),
    "SI.POV.DDAY": ("economy", "% of population"),
}
