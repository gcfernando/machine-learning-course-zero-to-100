"""Make the retained contact sheets used by the full agent visual review."""
import json
from pathlib import Path
import textwrap
import sys
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]

def main():
    out=ROOT/'evidence/visual-code/full'
    out.mkdir(exist_ok=True)
    rows=json.loads((out.parent/'full-reviewed.json').read_bytes())['units']
    font_name='arial.ttf' if sys.platform=='win32' else 'DejaVuSans.ttf'
    font=ImageFont.truetype(font_name,20)
    small=ImageFont.truetype(font_name,17)
    for first in range(0,len(rows),6):
        canvas=Image.new('RGB',(2400,1850),'white')
        draw=ImageDraw.Draw(canvas)
        for index,row in enumerate(rows[first:first+6]):
            x=(index%2)*1200
            y=(index//2)*615
            draw.text((x+10,y+5),row['id'],fill='black',font=font)
            with Image.open(ROOT/row['image']) as picture:
                picture=picture.convert('RGB')
                picture.thumbnail((1180,480))
                canvas.paste(picture,(x+8,y+30))
            output='OUTPUT '+row['observed_output'].replace('\n',' | ')
            for line_number,line in enumerate(textwrap.wrap(output,130)[:4]):
                draw.text((x+10,y+516+line_number*19),line,fill='black',font=small)
        canvas.save(out/f'batch-{first//6:02}.png')
    print(len(rows),'reviewed PNG cases on',len(range(0,len(rows),6)),'sheets')

if __name__=='__main__':main()
