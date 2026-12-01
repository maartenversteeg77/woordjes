import os
B=os.path.dirname(os.path.abspath(__file__))
import json, re
W=json.load(open(os.path.join(B,'words.json'),encoding='utf8'))
lijsten=[]
FIXA={('3.A','age / agrum'):'ager / agrum',('10.A','scribo'):'scribo (scribĕre)'}
EXTRA={}
FIXB={('2.A','mutat'):'(1.) (hij/zij/het) verandert / (2.) (hij/zij/het) verwisselt',('10.A','scribo'):'schrijven',('2.4','tu sais'):'je kunt (kunnen) / je weet (weten)'}
kl=lambda c:(int(c.split('.')[0]),c.split('.')[1])
for ch in sorted(W, key=kl):
    lijsten.append({'id':ch,'naam':ch,'woorden':[[FIXA.get((ch,a),a), FIXB.get((ch,a),b)] for a,b in W[ch]['pairs']] + EXTRA.get(ch,[])})
Z=json.load(open(os.path.join(B,'zinnen.json'),encoding='utf8'))
zinnen=[{'id':ch,'naam':ch,'zinnen':Z[ch]} for ch in sorted(Z, key=kl)]
D=json.load(open(os.path.join(B,'duits.json'),encoding='utf8'))
ko=lambda c:[int(x) for x in c.split('.')]
# Kapitel 4 houdt zijn oude id's (voortgang blijft); Kapitel 5 krijgt het voorvoegsel K5-
DL=[{'id':c,'naam':'K4 · '+c,'woorden':D['woorden'][c]} for c in sorted(D['woorden'],key=ko) if D['woorden'][c]]
DL+=[{'id':'K5-'+c,'naam':'K5 · '+c,'woorden':D['kapitel5'][c]} for c in sorted(D['kapitel5'],key=ko)]
DZ=[{'id':c,'naam':'K4 · '+c,'zinnen':D['zinnen'][c]} for c in sorted(D['zinnen'],key=ko) if D['zinnen'][c]]
F=json.load(open(os.path.join(B,'frans.json'),encoding='utf8'))
FL=[{'id':c,'naam':c,'woorden':[[a,FIXB.get((c,a),b)] for a,b in F['woorden'][c]]} for c in sorted(F['woorden'],key=ko)]
HD=['Typ bij een zelfstandig naamwoord het lidwoord erbij: <em>die Gurke</em>, niet alleen <em>Gurke</em>. Zonder lidwoord komt het woord bij Verkeerd gespeld. Het meervoud hoeft niet.','Umlauts tellen mee: <em>kalter</em> in plaats van <em>kälter</em> is verkeerd gespeld. Geen umlaut op je toetsenbord? Typ <em>ae</em>, <em>oe</em>, <em>ue</em> of <em>ss</em>: <em>kaelter</em> en <em>dreissigste</em> zijn goed.']
HF=['Typ bij een zelfstandig naamwoord het lidwoord erbij: <em>la victoire</em>, niet alleen <em>victoire</em>. Zonder lidwoord komt het woord bij Verkeerd gespeld. Wat tussen haakjes staat, zoals (m) of (f), hoef je niet te typen.','Accenten tellen mee: <em>equipe</em> in plaats van <em>équipe</em> is verkeerd gespeld.','Staan er twee vormen, zoals <em>fou, folle</em>? Dan is één van de twee genoeg.']
E=json.load(open(os.path.join(B,'engels.json'),encoding='utf8'))
# correcties op StudyGo: [nieuwe term, nieuw antwoord]
EFIX={('2.c','colleague'):['colleague','collega'],('2.c','to pasticipate'):['to participate','meedoen'],('2.c','to address'):['to address','(een probleem) aanpakken'],('2.e','to look pale'):['to look pale','er bleek uitzien / er pips uitzien'],('2.e','toothache'):['toothache','kiespijn / tandpijn'],('2.h','to breathe in/ out'):['to breathe in / to breathe out','inademen / uitademen']}
EL=[{'id':c,'naam':c,'woorden':[EFIX.get((c,a),[a,b]) for a,b in E['woorden'][c]]} for c in sorted(E['woorden'])]
HE=['Bij werkwoorden mag je <em>to</em> weglaten: <em>bend</em> en <em>to bend</em> zijn allebei goed.']
G=json.load(open(os.path.join(B,'grieks.json'),encoding='utf8'))
GL=[{'id':c,'naam':c,'woorden':G['woorden'][c]} for c in sorted(G['woorden'])]
GZ=[{'id':c,'naam':c,'zinnen':G['zinnen'][c]} for c in sorted(G['zinnen'])]
data={'latijn':{'naam':'Latijn','bron':'Minerva deel 1, 1/2/3 vwo','lijsten':lijsten,'zinnen':zinnen,'voorrang':['2.A|'+w[0] for w in EXTRA.get('2.A',[])]},
      'grieks':{'naam':'Grieks','bron':G['bron'],'code':'grc','eenheid':'Tekst','eenheden':'Teksten','lijsten':GL,'zinnen':GZ,'naamvallen':G['naamvallen']},
      'duits':{'naam':'Duits','bron':'Na Klar! 1/2 vwo, 5e editie · Kapitel 4: Wien en Kapitel 5: Köln','code':'de','eenheid':'Lektion','eenheden':'Lektionen','richting':True,'hulp':HD,'lijsten':DL,'zinnen':DZ},'frans':{'naam':'Frans','bron':F['bron'],'code':'fr','richting':True,'hulp':HF,'lijsten':FL},'engels':{'naam':'Engels','bron':E['bron'],'code':'en','richting':True,'hulp':HE,'lijsten':EL}}
t=open(os.path.join(B,'template.html'),encoding='utf8').read()
t=t.replace('/*DATA*/',json.dumps(data,ensure_ascii=False)).replace('/*MATCH*/',open(os.path.join(B,'match.js'),encoding='utf8').read())
t=t.replace("esc(w.chn) + '</span></div>'","eenh() + ' ' + esc(w.chn) + '</span></div>'",1)
t=t.replace("esc(CAT[R.from].n) + ' · ' + esc(w.chn)","esc(CAT[R.from].n) + ' · ' + eenh().toLowerCase() + ' ' + esc(w.chn)")
open(os.path.join(B,'..','claude-versie.html'),'w',encoding='utf8').write(t)
title=re.search(r'<title>.*?</title>',t,re.S).group(0); links=''.join(re.findall(r'<link [^>]*>\n?',t))
style=re.search(r'<style>.*?</style>',t,re.S).group(0).replace('* { box-sizing: border-box; }','html { color-scheme: light; }\n* { box-sizing: border-box; }\nbody { margin: 0; }',1)
rest=t[t.index('<div id="app"></div>'):]
open(os.path.join(B,'..','public','index.html'),'w',encoding='utf8').write(f'<!doctype html>\n<html lang="nl">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n{title}\n{links}{style}\n</head>\n<body>\n{rest}\n</body>\n</html>\n')
print('gebouwd')
