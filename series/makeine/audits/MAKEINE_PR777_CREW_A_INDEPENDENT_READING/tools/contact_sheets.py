# Build labelled contact sheets (4x3 thumbnails) of REF-ARTWORKS pages in spine order, for visual triage.
import csv,os,sys
from PIL import Image,ImageDraw,ImageFont
root=sys.argv[1]; out=os.path.join(root,'contact_sheets'); os.makedirs(out,exist_ok=True)
rows=list(csv.DictReader(open(os.path.join(root,'images.tsv'),encoding='utf-8'),delimiter='\t'))
W,H=480,680; C,R=4,3; per=C*R
font=ImageFont.truetype('arial.ttf',26)
idx=[]
for k in range(0,len(rows),per):
    sheet=Image.new('RGB',(C*W,R*(H+34)),'white'); d=ImageDraw.Draw(sheet)
    for j,r in enumerate(rows[k:k+per]):
        p=os.path.join(root,'images',r['zip_member'].replace('/','__'))
        im=Image.open(p).convert('RGB'); im.thumbnail((W-8,H-8))
        x=(j%C)*W; y=(j//C)*(H+34)
        sheet.paste(im,(x+4,y+34)); d.text((x+6,y+4),r['locator'].replace('REF-ARTWORKS:','')+' '+os.path.basename(p).replace('item__image__',''),fill='black',font=font)
    fn=os.path.join(out,f'sheet{k//per:02d}.jpg'); sheet.save(fn,quality=85); idx.append(fn)
print(len(rows),'pages ->',len(idx),'sheets')
