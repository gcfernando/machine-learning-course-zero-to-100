"""Rebuild authored paired teaching PNGs from their explicit preserved data.

Native Matplotlib plots are owned by their original scripts and are skipped.
Run from anywhere: python tools/rebuild_authored_figures.py
Only paired PNGs and a generation receipt are written; lessons/code are unchanged.
"""
from pathlib import Path
import hashlib
import argparse
import json
import math
from PIL import Image,ImageDraw,ImageFont
import matplotlib

ROOT=Path(__file__).resolve().parents[1]
WIDTH=840
INK='#172942'
BLUE='#126a91'
TEAL='#087f71'
BG='#f5f8fc'
FONTS=Path(matplotlib.get_data_path())/'fonts/ttf'
REG=ImageFont.truetype(str(FONTS/'DejaVuSans.ttf'),38)
BOLD=ImageFont.truetype(str(FONTS/'DejaVuSans-Bold.ttf'),40)
SMALL=ImageFont.truetype(str(FONTS/'DejaVuSans-Bold.ttf'),23)
MONO=ImageFont.truetype(str(FONTS/'DejaVuSansMono.ttf'),34)
AXIS=ImageFont.truetype(str(FONTS/'DejaVuSans.ttf'),29)


def wrap(text,font,width):
    result=[]
    for paragraph in str(text).split('\n'):
        if not paragraph:result.append('');continue
        remaining=paragraph
        while remaining:
            if font.getlength(remaining)<=width:result.append(remaining);break
            stop=len(remaining)
            while stop>1 and font.getlength(remaining[:stop])>width:stop-=1
            space=remaining.rfind(' ',0,stop+1)
            if space>0:stop=space
            result.append(remaining[:stop]);remaining=remaining[stop:]
            if remaining.startswith(' '):remaining=remaining[1:]
    return result


def text_height(lines,font,gap=10):return len(lines)*(font.size+gap)


def draw_lines(draw,xy,lines,font=REG,fill=INK,gap=10):
    x,y=xy
    for line in lines:draw.text((x,y),line,font=font,fill=fill);y+=font.size+gap
    return y


def header(row):
    title=wrap(row.get('panel_title') or row['title'],BOLD,WIDTH-96)
    height=112+text_height(title,BOLD,10)
    return title,height


def start(row,height):
    title,head=header(row)
    image=Image.new('RGB',(WIDTH,height),BG);draw=ImageDraw.Draw(image)
    draw.rounded_rectangle((24,24,WIDTH-24,height-24),radius=24,fill='white',outline='#cfdae7',width=2)
    badge='FIGURE '+row['id'];length=SMALL.getlength(badge)+32
    draw.rounded_rectangle((48,44,48+length,86),radius=12,fill=BLUE)
    draw.text((64,49),badge,font=SMALL,fill='white')
    draw_lines(draw,(48,104),title,BOLD)
    return image,draw,head


def card_layout(label,font=REG):
    lines=wrap(label,font,WIDTH-156)
    return lines,max(108,42+text_height(lines,font,10))


DISPLAY_SPACING = json.loads((ROOT / "evidence/visual-refresh/label-spacing.json").read_bytes())
SEMANTIC_DISPLAY = json.loads((ROOT / "evidence/visual-refresh/semantic-display.json").read_bytes())


def flow(row):
    labels = SEMANTIC_DISPLAY.get(row['id'], DISPLAY_SPACING.get(row['id'], {})).get('display', row['labels'])
    layout=[card_layout(label) for label in labels]
    _,head=header(row);gap=38 if row.get('directional',True) else 20; height=head+sum(h for _,h in layout)+gap*(len(labels)-1)+72
    image,draw,y=start(row,height)
    for index,(lines,h) in enumerate(layout):
        draw.rounded_rectangle((48,y,WIDTH-48,y+h),radius=16,fill='#edf5fb' if index%2==0 else '#eaf6f1',outline='#abc2d7',width=2)
        draw_lines(draw,(76,y+20),lines)
        y+=h
        if index+1<len(layout) and row.get('directional',True):
            draw.line((WIDTH//2,y+7,WIDTH//2,y+28),fill=BLUE,width=4)
            draw.polygon([(WIDTH//2-9,y+22),(WIDTH//2+9,y+22),(WIDTH//2,y+33)],fill=BLUE)
            y+=38
        elif index+1<len(layout):y+=20
    return image,{'rendered_labels':labels,'layout':'vertical wrapped flow' if row.get('directional',True) else 'independent stacked cards without arrows'}


def input_output(row):
    items=[('INPUT: '+row['input_name'],row['input_repr']),('OBSERVED OUTPUT',row['observed_output'])]
    layout=[]
    for title,value in items:
        lines=wrap(value,MONO,WIDTH-156);layout.append((title,lines,86+text_height(lines,MONO,10)))
    _,head=header(row);height=head+sum(h for _,_,h in layout)+112
    image,draw,y=start(row,height)
    for index,(title,lines,h) in enumerate(layout):
        draw.rounded_rectangle((48,y,WIDTH-48,y+h),radius=16,fill='#edf5fb' if index==0 else '#eaf6f1',outline='#abc2d7',width=2)
        draw.text((76,y+20),title,font=SMALL,fill=BLUE if index==0 else TEAL)
        draw_lines(draw,(76,y+62),lines,MONO)
        y+=h
        if index==0:
            draw.line((WIDTH//2,y+7,WIDTH//2,y+28),fill=BLUE,width=4)
            draw.polygon([(WIDTH//2-9,y+22),(WIDTH//2+9,y+22),(WIDTH//2,y+33)],fill=BLUE);y+=40
    return image,{'input_name':row['input_name'],'input_repr':row['input_repr'],'observed_output':row['observed_output'],'layout':'complete wrapped input and output; no truncation'}


def comparison(row):
    override=SEMANTIC_DISPLAY.get(row['id'],{});cells=override.get('cells',row['cells']);caption=wrap(override.get('caption',row['caption']),REG,WIDTH-104)
    _,head=header(row);cell_width=(WIDTH-120)//2
    layouts=[wrap(cell,REG,cell_width-36) for cell in cells]
    heights=[max(116,40+text_height(lines,REG,8)) for lines in layouts]
    heights_by_row=[max(heights[i:i+2]) for i in range(0,len(cells),2)]
    height=head+sum(heights_by_row)+20*len(heights_by_row)+text_height(caption,REG)+92
    image,draw,y=start(row,height)
    for start_index,h in zip(range(0,len(cells),2),heights_by_row):
        for offset in range(2):
            index=start_index+offset
            if index>=len(cells):break
            x=48+offset*(cell_width+24)
            draw.rounded_rectangle((x,y,x+cell_width,y+h),radius=16,fill='#edf5fb' if index%2==0 else '#eaf6f1',outline='#abc2d7',width=2)
            draw_lines(draw,(x+18,y+20),layouts[index],REG,gap=8)
        y+=h+20
    draw_lines(draw,(52,y+12),caption,REG)
    return image,{'cells':cells,'caption':row['caption'],'layout':'separate comparison cells, not a directional flow'}


def bars(row):
    names,values=row['names'],row['values'];_,head=header(row)
    unit=wrap(row['unit'],REG,WIDTH-104)
    heights=[text_height(wrap(name,REG,WIDTH-120),REG)+66 for name in names]
    height=head+sum(heights)+text_height(unit,REG)+164
    image,draw,y=start(row,height)
    low=min(0,min(values));high=max(values);high=high if high>0 else 1
    mixed=low<0<high
    if mixed:
        step=.05;low=math.floor(low/step)*step;high=math.ceil(high/step)*step
        ticks=[round(low+i*step,8) for i in range(round((high-low)/step)+1)]
    elif all(float(v).is_integer() for v in values):
        step=max(1,math.ceil((high-low)/4));ticks=list(range(int(low),int(high)+1,step))
        if high not in ticks:ticks.append(high)
    else:ticks=[low+(high-low)*i/4 for i in range(5)]
    extent=high-low
    x0,x1=112,730
    x=lambda v:x0+(v-low)/extent*(x1-x0)
    rowtops=[]
    for index,(name,value,h) in enumerate(zip(names,values,heights)):
        draw_lines(draw,(52,y),wrap(name,REG,WIDTH-120),REG)
        bar_y=y+h-44;zero=x(0);end=x(value)
        draw.line((x0,bar_y+13,x1,bar_y+13),fill='#dce6ef',width=2)
        if abs(end-zero)>0:draw.rounded_rectangle((min(zero,end),bar_y,max(zero,end),bar_y+26),radius=6,fill=BLUE if index%2==0 else TEAL)
        label=f'{value:g}';label_width=AXIS.getlength(label)
        label_x=min(WIDTH-54-label_width,end+12) if value>=0 else max(50,end-label_width-12)
        draw.text((label_x,bar_y-7),label,font=AXIS,fill=INK)
        draw.line((zero,bar_y-5,zero,bar_y+33),fill=INK,width=2)
        rowtops.append(bar_y);y+=h
    axis_y=y+16
    draw.line((x0,axis_y,x1,axis_y),fill=INK,width=2)
    for value in ticks:
        px=x(value);draw.line((px,axis_y,px,axis_y+9),fill=INK,width=2)
        label=f'{value:g}';draw.text((px-AXIS.getlength(label)/2,axis_y+15),label,font=AXIS,fill=INK)
    draw_lines(draw,(52,axis_y+64),unit,REG)
    return image,{'names':names,'values':values,'unit':row['unit'],'zero_baseline':True,'layout':'horizontal quantitative bars'}


def number_line(row):
    _,head=header(row);caption=wrap(row['caption'],REG,WIDTH-104)
    height=head+360+text_height(caption,REG)+76
    image,draw,y=start(row,height);left,right=(170,WIDTH-170) if row.get('callouts') else (90,WIDTH-90);axis_y=y+202
    x=lambda value:left+(value-row['limits'][0])/(row['limits'][1]-row['limits'][0])*(right-left)
    draw.line((left,axis_y,right,axis_y),fill=INK,width=3)
    for value in row.get('ticks',list(range(int(row['limits'][0]),int(row['limits'][1])+1,5))):
        px=x(value);draw.line((px,axis_y-9,px,axis_y+9),fill=INK,width=2);label=('+'+str(value)) if row.get('callouts') and value>0 else str(value);draw.text((px-AXIS.getlength(label)/2,axis_y+20),label,font=AXIS,fill=INK)
    for index,value in enumerate(row['values']):
        px=x(value);draw.ellipse((px-8,axis_y-8,px+8,axis_y+8),fill=TEAL)
        if row.get('callouts') and str(value) not in row['callouts']:continue
        label_y=axis_y-70-(index%2)*64
        draw.line((px,axis_y-13,px,label_y+38),fill='#8ca9ba',width=2)
        label=row.get('callouts',{}).get(str(value),str(value));draw.text((px-REG.getlength(label)/2,label_y),label,font=REG,fill=INK)
    draw_lines(draw,(52,y+286),wrap(row['unit'],REG,WIDTH-104),REG)
    draw_lines(draw,(52,y+350),caption,REG)
    return image,{'values':row['values'],'limits':row['limits'],'unit':row['unit'],'caption':row['caption'],'layout':'proportional number line; alternating labels avoid overlap'}


def packing_rule(row):
    _,head=header(row);height=head+640
    image,draw,y=start(row,height);left,right,top,bottom=150,750,y+72,y+438
    px=lambda v:left+(v-row['xlimits'][0])/(row['xlimits'][1]-row['xlimits'][0])*(right-left)
    py=lambda v:bottom-(v-row['ylimits'][0])/(row['ylimits'][1]-row['ylimits'][0])*(bottom-top)
    draw.line((left,top,left,bottom,right,bottom),fill=INK,width=3)
    for value in [0,1,3,5,7,9,11]:
        yy=py(value);draw.line((left,yy,right,yy),fill='#dce6ef',width=2);label=str(value);draw.text((left-18-AXIS.getlength(label),yy-16),label,font=AXIS,fill=INK)
    for value in row['xs']:
        xx=px(value);draw.text((xx-12,bottom+16),str(value),font=AXIS,fill=INK)
    points=[(px(x),py(yv)) for x,yv in zip(row['xs'],row['ys'])]
    draw.line(points,fill=BLUE,width=5)
    for index,((xx,yy),xv,yv) in enumerate(zip(points,row['xs'],row['ys'])):
        draw.ellipse((xx-8,yy-8,xx+8,yy+8),fill=BLUE)
        label=f'({xv}, {yv})';dx=-REG.getlength(label)-10 if index==len(points)-1 else 12
        draw.text((xx+dx,yy-50),label,font=AXIS,fill=INK)
    draw_lines(draw,(52,y),wrap(row['yunit'],REG,WIDTH-104),REG)
    draw_lines(draw,(52,bottom+70),wrap(row['xunit'],REG,WIDTH-104),REG)
    draw_lines(draw,(52,bottom+133),['Rule: minutes = 3 + 2 x parcels'],AXIS)
    return image,{'xs':row['xs'],'ys':row['ys'],'xunit':row['xunit'],'yunit':row['yunit'],'xlimits':row['xlimits'],'ylimits':row['ylimits'],'layout':'original proportional line graph and point values'}



def unit_grid(row):
    _,head=header(row);height=head+480
    image,draw,y=start(row,height)
    for index,(name,value) in enumerate(zip(row['names'],row['values'])):
        draw.text((52,y),f'{name}: {value} minutes',font=REG,fill=INK)
        for item in range(value):
            x=76+item*106
            draw.rounded_rectangle((x,y+65,x+76,y+141),radius=8,fill=BLUE if index==0 else TEAL)
        y+=178
    draw_lines(draw,(52,y+18),wrap(row['unit'],REG,WIDTH-104),REG)
    return image,{'names':row['names'],'minute_squares':row['values'],'unit':row['unit'],'layout':'one square per minute, equal square area for both rows'}

RENDERERS={'unit-grid':unit_grid,'flow':flow,'input-output':input_output,'comparison-cells':comparison,'bars':bars,'number-line':number_line,'packing-rule':packing_rule}

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--ids',nargs='+');args=parser.parse_args()
    specs=json.loads((ROOT/'evidence/visual-refresh/specs.json').read_bytes())['pairs'];records=[]
    for row in specs:
        if row['kind']=='native-plot-root-owned' or (args.ids and row['id'] not in args.ids):continue
        image,meaning=RENDERERS[row['kind']](row);target=ROOT/row['image'];image.save(target,optimize=True)
        records.append({'id':row['id'],'image':row['image'],'kind':row['kind'],'width':image.width,'height':image.height,'image_sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'baseline_sha256':row['checkpoint06_sha256'],'meaning':meaning,'status':'rendered; fresh visual inspection required'})
    rendered_count=len(records)
    output=ROOT/'evidence/visual-refresh/authored-generation.json'
    if args.ids and output.exists():
        previous=json.loads(output.read_bytes())['records'];updated={r['id']:r for r in previous};updated.update({r['id']:r for r in records});records=list(updated.values())
    output.write_text(json.dumps({'method':'Graphics-only rebuild from exact published labels, original case0 values or explicit original chart arrays. Dynamic pixel-based wrapping; no truncation. No source lesson/code changed.','count':len(records),'records':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Rendered',rendered_count,'authored paired figures; native scripts skipped; receipt covers',len(records))

if __name__=='__main__':main()
