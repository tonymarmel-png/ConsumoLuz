import pandas as pd
import json
import datetime

def parse_hora(val):
    if isinstance(val, (datetime.time, datetime.datetime)):
        return 24 if val.hour == 0 else val.hour
    s = str(val)
    if ':' in s:
        h = int(s.split(':')[-3].split(' ')[-1])
        return 24 if h == 0 else h
    return int(float(s))

def infer_periodo(row, per_map):
    if pd.notna(row['Periodo']) and row['Periodo'] in per_map:
        return row['Periodo']
    if row['Dia'] in ['sábado', 'domingo']:
        return 'VALLE'
    h = int(row['Hora_num'])
    if 1 <= h <= 8:
        return 'VALLE'
    elif h in [9, 10, 15, 16, 17, 18, 23, 24]:
        return 'LLANO'
    return 'PUNTA'

def build_json():
    cups_list = ["ES0022000008159776MF1P", "ES0021000007385999YY"]
    inst_list = ["Madrid", "Mascaraque"]
    dias_list = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    meses_list = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    periodos_list = ["VALLE", "LLANO", "PUNTA"]

    inst_map = {v: i for i, v in enumerate(inst_list)}
    dia_map = {v: i for i, v in enumerate(dias_list)}
    mes_map = {v: i for i, v in enumerate(meses_list)}
    per_map = {v: i for i, v in enumerate(periodos_list)}

    # 1. Madrid
    df_mad = pd.read_excel('WEBCONSUMOMadrid.xlsx', sheet_name=0, usecols=range(9))
    df_mad = df_mad.dropna(subset=['CUPS', 'Fecha']).copy()
    df_mad['Instalación'] = 'Madrid'
    df_mad['Fecha_str'] = pd.to_datetime(df_mad['Fecha']).dt.strftime('%Y-%m-%d')
    df_mad['Hora_num'] = df_mad['Hora'].astype(int)
    df_mad['Exportación_KWh'] = 0.0
    df_mad.rename(columns={'Gasto luz sin IVA': 'Euros', 'Día de la Semana': 'Dia'}, inplace=True)

    # 2. Mascaraque
    df_mas = pd.read_excel('WEBCONSUMOMASCARAQUE.xlsx', sheet_name=0, usecols=range(10))
    df_mas = df_mas.dropna(subset=['CUPS', 'Fecha']).copy()
    df_mas['Instalación'] = 'Mascaraque'
    df_mas['Fecha_str'] = pd.to_datetime(df_mas['Fecha'], dayfirst=True).dt.strftime('%Y-%m-%d')
    df_mas['Hora_num'] = df_mas['Hora'].apply(parse_hora)
    df_mas.rename(columns={'Exportación FV': 'Exportación_KWh', 'Gasto luz con IVA': 'Euros', 'Día de la Semana': 'Dia'}, inplace=True)

    cols = ['Instalación', 'CUPS', 'Fecha_str', 'Hora_num', 'Consumo_KWh', 'Exportación_KWh', 'Dia', 'Mes', 'Año', 'Periodo', 'Euros']
    df_all = pd.concat([df_mad[cols], df_mas[cols]], ignore_index=True)
    df_all['Consumo_KWh'] = df_all['Consumo_KWh'].fillna(0)
    df_all['Exportación_KWh'] = df_all['Exportación_KWh'].fillna(0)
    df_all['Euros'] = df_all['Euros'].fillna(0)
    df_all['Año'] = df_all['Año'].astype(int)
    df_all['Mes'] = df_all['Mes'].str.strip().str.lower()
    df_all['Dia'] = df_all['Dia'].str.strip().str.lower()
    df_all['Periodo'] = df_all['Periodo'].astype(str).str.strip().str.upper()
    df_all['Periodo'] = df_all.apply(lambda r: infer_periodo(r, per_map), axis=1)

    rows = [
        [
            inst_map[r.Instalación],
            r.Fecha_str,
            int(r.Hora_num),
            round(float(r.Consumo_KWh), 3),
            round(float(r.Exportación_KWh), 3),
            dia_map[r.Dia],
            mes_map[r.Mes],
            int(r.Año),
            per_map[r.Periodo],
            round(float(r.Euros), 4)
        ]
        for r in df_all.itertuples(index=False)
    ]

    payload = {
        "meta": {
            "cups": cups_list,
            "inst": inst_list,
            "dias": dias_list,
            "meses": meses_list,
            "periodos": periodos_list,
            "updated": datetime.date.today().isoformat()
        },
        "rows": rows
    }

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, separators=(',', ':'), ensure_ascii=False)
    print(f"Generado data.json con {len(rows)} registros.")

if __name__ == "__main__":
    build_json()
