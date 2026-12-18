import re, html, json, glob, sys
out=[]
for f in sorted(glob.glob(sys.argv[1]+'/chapters/*.xml')):
    t=open(f,encoding='utf-8').read()
    for m in re.finditer(r'<jbo>(.*?)</jbo>', t, re.S):
        s=re.sub(r'<[^>]+>','',m.group(1))
        s=html.unescape(s); s=re.sub(r'\s+',' ',s).strip()
        if s: out.append({"chapter":f.split('/')[-1][:2],"text":s})
json.dump(out,open('cll_examples.json','w'),ensure_ascii=False,indent=0)
print(len(out))
