import csv,glob,json,unicodedata,collections,sys,os
def nk(s):
    s='' if s is None else str(s)
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if unicodedata.category(c)!='Mn'); return s.strip().upper() or '—'
def ind(v):
    v=(v or '').strip().upper()
    try: return 1 if float(v.replace(',','.'))>0 else 0
    except: return 1 if v in ('S','SIM','Y','TRUE','X') else 0
src=sys.argv[1]; out=sys.argv[2]
agg=collections.Counter(); files=sorted(glob.glob(src+'/*.csv')); n=0; bad=0
for f in files:
    with open(f,encoding='utf-8-sig',newline='') as fh:
        r=csv.reader(fh,delimiter='|'); hd=[h.strip().upper() for h in next(r)]; ix={h:i for i,h in enumerate(hd)}
        assert [hd[6],hd[7],hd[16],hd[22]]==['AT','ES','CIDADE','NOM_CLUSTER'],[hd[6],hd[7],hd[16],hd[22]]
        for row in r:
            if len(row)<len(hd): bad+=1; continue
            g=lambda c: row[ix[c]]
            d=g('DAT_REFERENCIA').strip()[:10]
            try: h=int(float(g('HOR_REFERENCIA')))
            except: bad+=1; continue
            k=(d,h,nk(g('NOM_SEGMENTO')),nk(g('NOM_CLUSTER')),nk(row[22]),nk(row[7]),nk(row[16]),nk(row[6]),ind(g('IND_VOZ')),ind(g('IND_BANDALARGA')),ind(g('IND_TV')),g('COD_ID').strip())
            agg[k]+=1; n+=1
dims=[{} for _ in range(8)]
def enc(i,v):
    d=dims[i]
    if v not in d: d[v]=len(d)
    return d[v]
rows=[]
for k,q in agg.items():
    rows.append([enc(0,k[0]),k[1],enc(1,k[2]),enc(2,k[3]),enc(3,k[4]),enc(4,k[5]),enc(5,k[6]),enc(6,k[7]),k[8]*4+k[9]*2+k[10],q,k[11]])
dates=sorted(dims[0])
data={'name':'pasta Média — %d arquivos (%s a %s)'%(len(files),os.path.basename(files[0])[:8],os.path.basename(files[-1])[:8]),'rows':n,
 'lvn':['NOM_CLUSTER','ES','CIDADE','AT'],'dims':[list(d) for d in dims],'r':rows}
json.dump(data,open(out,'w'),separators=(',',':'),ensure_ascii=False)
print(n,'linhas',bad,'ruins',len(rows),'agregados',os.path.getsize(out),'bytes',dates[0],dates[-1],len(dates))
print('clusters',list(dims[2]),'segs',list(dims[1]))
