"""Build all or selected fresh-authored contact sheets without touching PNGs."""
from pathlib import Path
import argparse,hashlib,json
from PIL import Image,ImageDraw,ImageFont
import matplotlib
ROOT=Path(__file__).resolve().parents[1]

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--batches',type=int,nargs='+');args=parser.parse_args()
    rows=json.loads((ROOT/'evidence/visual-refresh/authored-generation.json').read_bytes())['records']
    font=ImageFont.truetype(str(Path(matplotlib.get_data_path())/'fonts/ttf/DejaVuSans-Bold.ttf'),24)
    out=ROOT/'evidence/visual-refresh/contact';out.mkdir(exist_ok=True)
    index=[]
    for first in range(0,len(rows),6):
        batch=first//6;target=out/f'authored-{batch:02}.jpg';selected=args.batches is None or batch in args.batches
        if selected:
            sheet=Image.new('RGB',(2400,2700),'#e9edf3');draw=ImageDraw.Draw(sheet)
            for place,row in enumerate(rows[first:first+6]):
                x=(place%2)*1200;y=(place//2)*900
                draw.text((x+14,y+10),row['id']+' / '+row['kind'],font=font,fill='#172942')
                with Image.open(ROOT/row['image']) as picture:
                    picture=picture.convert('RGB');picture.thumbnail((1170,830));sheet.paste(picture,(x+(1200-picture.width)//2,y+50))
            sheet.save(target,quality=88,optimize=True)
        index.append({'batch':batch,'sheet':target.relative_to(ROOT).as_posix(),'sheet_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'images':[{'id':row['id'],'image':row['image'],'image_sha256':hashlib.sha256((ROOT/row['image']).read_bytes()).hexdigest()} for row in rows[first:first+6]]})
    result={'version':'authored-contact07-current','specs_sha256':hashlib.sha256((ROOT/'evidence/visual-refresh/specs.json').read_bytes()).hexdigest(),'images':len(rows),'sheets':index}
    for name in ['label-spacing.json','semantic-display.json']:
        path=ROOT/'evidence/visual-refresh'/name
        if path.exists():result[name+'_sha256']=hashlib.sha256(path.read_bytes()).hexdigest()
    (ROOT/'evidence/visual-refresh/contact-index.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print('Contact index updated; redrawn batches',args.batches if args.batches is not None else 'all')

if __name__=='__main__':main()
