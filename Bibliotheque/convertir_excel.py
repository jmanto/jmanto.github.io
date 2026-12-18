import openpyxl, json, sys, datetime
src, out = sys.argv[1], sys.argv[2]
ws = openpyxl.load_workbook(src, data_only=True)['Livres']
def num(v):
    if v is None or v == '': return None
    try: f=float(v); return int(f) if f==int(f) else f
    except: return None
def s(v):
    if v is None: return ''
    return str(v).strip()
books=[]
for i,r in enumerate(ws.iter_rows(min_row=2, values_only=True)):
    r=list(r)+[None]*12
    if not s(r[1]): continue
    d=r[11]
    books.append({
      "id": len(books)+1,
      "lu": s(r[0]).lower()=='o',
      "titre": s(r[1]), "details": s(r[2]), "auteurs": s(r[3]),
      "annee": num(r[4]), "pages": num(r[5]),
      "domaine": s(r[6]), "langue": s(r[7]), "editeur": s(r[8]),
      "format": s(r[9]), "achat": s(r[10]),
      "ajout": d.date().isoformat() if isinstance(d,datetime.datetime) else s(d),
    })
with open(out,'w',encoding='utf-8') as f:
    f.write('[\n'+',\n'.join(json.dumps(b,ensure_ascii=False,separators=(',',':')) for b in books)+'\n]\n')
print(len(books),'livres')
