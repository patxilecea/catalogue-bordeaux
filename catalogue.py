"""Générer le catalogue PDF avec Python et reportlab depuis offres.json."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from pathlib import Path
from urllib.parse import quote
import json
base=Path(__file__).parent
rows=json.loads((base/'offres.json').read_text())
mail='Patxi.lecea@gmail.com'
c=Canvas(str(base/'Bordeaux.pdf'),pagesize=(595,842))
c.setTitle('Bordeaux • 90 services de proximité et à distance')
c.setAuthor('Patxi Lécéa')
dark='#102F36'
green='#00675C'
org='#A13C1C'
def txt(x,y,s,size=11,b=False,col=dark):
 c.setFont('Helvetica-Bold' if b else 'Helvetica',size)
 c.setFillColor(col)
 c.drawString(x,842-y,s)
def wrap(x,y,s,w,size,b=False,col=dark):
 for line in simpleSplit(s,'Helvetica-Bold' if b else 'Helvetica',size,w):
  txt(x,y,line,size,b,col)
  y+=size+2
 return y
def start(n):
 c.setFillColor('#FAF8F1')
 c.rect(0,0,595,842,fill=1,stroke=0)
 txt(34,36,'PATXI LÉCÉA     /     BORDEAUX ET À DISTANCE',10,True,green)
 txt(500,36,f'{n:02}   /   16',10,True)
 txt(34,812,mail,11,True,green)
 c.linkURL('mailto:'+mail,(32,20,220,48))
 txt(265,812,'Projet de lancement   /   Tarifs indicatifs en euros',10)
 if n>1:
  txt(35,65,'Retour au sommaire',10,True,green)
  c.linkRect('', 'index',(33,770,165,792),relative=0)
start(1)
c.bookmarkPage('index')
txt(34,100,'Un coup de main à Bordeaux',32,True)
txt(34,137,'90 services pour les particuliers, les associations et les professionnels.',14)
wrap(34,176,'Choisissez une rubrique puis cliquez sur Écrire pour préparer votre demande. Précisez votre quartier ou indiquez si vous préférez une intervention à distance. Gardez vos documents personnels pour un échange ultérieur.',510,12)
families={}
for i,r in enumerate(rows):
 for f in r['familles']:families.setdefault(f,[]).append(i)
for j,(f,indices) in enumerate(sorted(families.items(),key=lambda z:next(k for k in z[1] if rows[k]["familles"][0]==z[0]))):
 indices=sorted(indices,key=lambda k: rows[k]["familles"][0]!=f)
 y=254+j*33
 txt(35,y,f,13,True)
 txt(466,y,str(len(indices))+' offres',10)
 txt(530,y,str(indices[0]//6+2).zfill(2),12,True,green)
 c.linkRect('',str(indices[0]),(32,838-y,563,859-y),relative=0)
wrap(34,704,'Demandes sans engagement. Aucune commande, réservation ou avance de paiement. La faisabilité, le tarif total et la date restent à confirmer après vérification des conditions d’exercice. Les services indiqués « Information » ne sont pas ouverts à la réservation.',518,11,False,org)
txt(34,766,'Deux services partagés entre rubriques sont comptés une seule fois dans les 90 offres.',10)
c.showPage()
for i,r in enumerate(rows):
 if i%6==0:start(i//6+2)
 y=94+(i%6)*118
 c.bookmarkHorizontalAbsolute(str(i),842-y+18)
 txt(35,y,f'{i+1:02}    '+ ' / '.join(r['familles']),9,True,green)
 if r['information']:txt(481,y,'Information',10,True,org)
 yy=wrap(35,y+18,r['nom'],423,13,True)
 txt(478,y+18,r['prix'],13,True)
 yy=wrap(35,yy+1,r['texte'],516,10.5)
 wrap(35,yy+1,r['unite'],411,10,False,green)
 txt(488,y+84,'Écrire',11,True,green)
 c.linkURL('mailto:'+mail+'?subject='+quote('Bordeaux %02d - '%(i+1)+r['nom'])+'&body='+quote('Bonjour Patxi,\nJe souhaite des renseignements.\n'+r['question']+'\n'),(468,842-y-93,560,842-y-65))
 c.setStrokeColor('#CADBD3')
 c.line(35,842-y-99,558,842-y-99)
 if i%6==5:c.showPage()
c.save()
