import json, re, datetime
from openpyxl import load_workbook
from build_guia import GUIA
import data7
F = '/home/claude/xl/RECURSERO INTEGRAL DEL DEPARTAMENTO JUDICIAL AVELLANEDA-LANÚS.xlsx'
wb = load_workbook(F)
def v(x): return '' if x is None else str(x).strip()
# Recursos
ws = wb['RECURSOS']
keys = ['id','n','j','a','s','serv','dest','dir','loc','tel','cel','mail','web','hor','of','ref','obs','est','kw','fue','fec','wsrc']
rec = []
for row in ws.iter_rows(min_row=5, values_only=True):
    if not row[0]: continue
    rec.append({k: v(row[i]) for i, k in enumerate(keys)})
# Sheets as blocks
def blocks(name, skip_cols=None):
    ws = wb[name]; out = []; cur = None; lasthead = None
    f1 = ws['A1'].fill.start_color.rgb if ws['A1'].fill and ws['A1'].fill.fill_type else None
    hdr1 = f1 in ('FF001F3864', '001F3864')
    title = '' if hdr1 else v(ws['A1'].value); sub = '' if hdr1 else v(ws['A2'].value)
    for row in ws.iter_rows(min_row=1 if hdr1 else 3):
        vals = [v(c.value) for c in row]
        while vals and not vals[-1]: vals.pop()
        if not vals: cur = None; continue
        fill = row[0].fill.start_color.rgb if row[0].fill and row[0].fill.fill_type else None
        if fill in ('FF001F3864', '001F3864'):
            cur = {'t': 'table', 'head': vals, 'rows': []}; out.append(cur); lasthead = vals; continue
        if fill in ('FF2F5496', '002F5496'):
            out.append({'t': 'group', 'title': vals[0]}); cur = {'t': 'table', 'head': lasthead, 'rows': []}; out.append(cur); continue
        if len(vals) == 1 and row[0].font.b:
            out.append({'t': 'section', 'title': vals[0]}); cur = None; continue
        if cur is None:
            cur = {'t': 'table', 'head': None, 'rows': []}; out.append(cur)
        cur['rows'].append(vals)
    out = [b for b in out if not (b['t'] == 'table' and not b['rows'])]
    return {'title': title, 'sub': sub, 'blocks': out}
sheets = {}
for key, name in [('oficios', 'VÍAS DE OFICIO'), ('correos', 'CORREOS PARA OFICIOS'), ('turnos', 'TURNOS'), ('dual', 'DISPOSITIVO DUAL'),
                  ('spb', 'UNIDADES SPB'), ('docs', 'DOCUMENTOS'), ('fuentes', 'FUENTES'), ('registro', 'REGISTRO')]:
    sheets[key] = blocks(name)
data = {'updated': datetime.date.today().strftime('%d/%m/%Y'), 'recursos': rec,
        'guia': [{'sit': g[0], 'rec': g[1], 'area': g[2], 'hoja': g[3]} for g in GUIA], 'sheets': sheets}
json.dump(data, open('/home/claude/app/data.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(rec), {k: len(s['blocks']) for k, s in sheets.items()})
