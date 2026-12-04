"""Rebuild ten supplementary chapter figures from authoritative course fixtures.

Use --write to publish the figures and provenance. With no arguments, replay
sources, render in memory and verify source values and published PNG integrity.
Add --exact-render for byte-for-byte regeneration in the recorded environment.
Source programs are executed unchanged; their printed output is retained.
"""
from contextlib import redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
from pathlib import Path
import argparse
import ast
import importlib.metadata
import json
import math
import platform
import runpy
import sys
import textwrap

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT/'evidence/checkpoint08/supplementary-provenance.json'
BLUE='#265FA8'; TEAL='#007E80'; ORANGE='#B96500'; PURPLE='#8052A2'; INK='#18323C'; GRAY='#526574'
PALETTE=[TEAL,BLUE,ORANGE,PURPLE]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':16,'axes.titlesize':21,'axes.titleweight':'bold','axes.labelsize':17,'xtick.labelsize':15,'ytick.labelsize':15,'legend.fontsize':13,'text.color':INK,'axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'axes.edgecolor':'#A0B1BC','axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white','axes.facecolor':'white','savefig.facecolor':'white','axes.axisbelow':True})


def execute(relative,capture_ablation=False):
    path=ROOT/relative;output=StringIO();rows=[]
    lines=path.read_text(encoding='utf-8-sig').splitlines()
    def tracer(frame,event,arg):
        if capture_ablation and event=='line' and frame.f_code.co_filename==str(path) and lines[frame.f_lineno-1].strip().startswith('differences.append('):
            rows.append({'seed':int(frame.f_locals['seed']),'errors':list(frame.f_locals['errors'])})
        return tracer
    previous=sys.gettrace()
    try:
        if capture_ablation:sys.settrace(tracer)
        with redirect_stdout(output):namespace=runpy.run_path(str(path),run_name='__supplementary_figure_source__')
    finally:sys.settrace(previous)
    record={'path':relative,'sha256':sha256(path.read_bytes()).hexdigest(),'stdout':output.getvalue()}
    return namespace,record,rows


def chart(title,subtitle,size=(8.5,5.8)):
    fig,ax=plt.subplots(figsize=size)
    fig.subplots_adjust(left=.15,right=.96,bottom=.23,top=.75)
    fig.text(.15,.94,title,fontsize=21,fontweight='bold',va='top')
    fig.text(.15,.86,textwrap.fill(subtitle,74),fontsize=13.5,color=GRAY,va='top')
    ax.grid(axis='y',color='#DDE6EB',linewidth=.9)
    return fig,ax


def bars(ax,labels,values,colors=None,formats=None):
    x=np.arange(len(values));artists=ax.bar(x,values,color=colors or [TEAL]*len(values),width=.58,edgecolor=INK,linewidth=.7)
    ax.set_xticks(x,labels)
    for i,bar in enumerate(artists):
        text=formats[i] if formats else f'{values[i]:.3f}'
        ax.annotate(text,(bar.get_x()+bar.get_width()/2,bar.get_height()),xytext=(0,8),textcoords='offset points',ha='center',va='bottom',fontsize=16,fontweight='bold')
    ax.set_ylim(0,max(values)*1.25)
    return artists


def source_note(fig,text):
    fig.text(.15,.035,textwrap.fill(text,80),fontsize=11.5,color=GRAY,va='bottom')


def build():
    results=[]
    def add(path,fig,data,sources,semantics):
        results.append({'path':path,'figure':fig,'data':data,'sources':sources,'semantic_checks':semantics})
    # The source supplies fitted candidate predictions and all development rows.
    ns,src,_=execute('examples/cleaning/7.4.3-comparison.py')
    values=[float(np.mean([abs(y-p) for y in ns['development']])) for p in ns['predictions']]
    assert np.allclose(values,[85/9,80/9,9])
    fig,ax=chart('Compare three outlier responses','Same 3 development rows; every prediction comes from 6 training rows')
    bars(ax,['Retain\nmean','Capped\nmean','Median'],values,PALETTE[:3]);ax.set_ylabel('Development MAE (units)')
    source_note(fig,'Zero baseline. Smaller MAE is better on this fixture; uncertainty is not estimated.')
    add('07-data-cleaning-and-preprocessing/04-handling-outliers/figures/7.4.3-comparison.png',fig,{'training':ns['training'],'development':ns['development'],'predictions':list(ns['predictions']),'mae':values},[src],['MAE is computed on the same development rows for every candidate','Bars start at zero','Prediction units and error units match the original fixture'])
    ns,src,_=execute('08-feature-engineering-and-feature-selection/05-feature-selection/examples/8-5-5.py')
    labels=list(ns['importance']);values=list(ns['importance'].values());assert values==[3.0,.2]
    fig,ax=chart('Read the change in error','Declared arithmetic fixture; baseline validation MAE = 2.0 minutes')
    bars(ax,['Items','Redundant ID'],values,[TEAL,ORANGE],['+3.0','+0.2']);ax.set_ylabel('Increase in validation MAE (minutes)')
    source_note(fig,'Same validation cohort. This arithmetic example does not estimate causal usefulness.')
    add('08-feature-engineering-and-feature-selection/05-feature-selection/figures/8-5-5-importance.png',fig,{'baseline_mae':ns['baseline_mae'],'changed_mae':ns['changed_mae'],'importance':ns['importance']},[src],['Bars show changes, not total MAE','Minutes are explicit','No fitted-model or causal claim is added'])
    ns,src,_=execute('11-ensemble-learning/forest-lab.py')
    labels=['forest','boost','stack'];values=[float(ns['mean_absolute_error'](ns['truth'],ns[name].predict(ns['test']))) for name in labels]
    assert [round(v,3) for v in values]==[.447,.406,.402]
    fig,ax=chart('Compare errors on 40 held-out orders','Models use the same 100 training rows and untouched 40-row test set')
    bars(ax,['Forest','Boost','Stack'],values,PALETTE[:3]);ax.set_ylabel('Test MAE (minutes)')
    source_note(fig,'Zero baseline. One synthetic test sample; small differences are not significance tests.')
    add('11-ensemble-learning/figures/held-out-errors.png',fig,{'model_names':labels,'mae_minutes':values,'training_rows':len(ns['train']),'held_out_rows':len(ns['test'])},[src],['Read actual fitted model predictions from the authoritative script namespace','All three errors use identical test rows','Zero baseline and three-decimal labels preserve the original comparison'])
    ns,src,_=execute('12-unsupervised-learning/01-clustering/examples/12-1.py')
    tree=ast.parse((ROOT/src['path']).read_text(encoding='utf-8-sig'))
    fit=next(n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='fit')
    measurements=np.asarray(ast.literal_eval(fit.args[0])).ravel();centers=ns['model'].cluster_centers_.ravel();fitted=ns['model'].labels_
    assert sorted(centers.tolist())==[1.,9.] and len(measurements)==6
    fig,ax=chart('Look for two compact groups','Six one-dimensional measurements; centers come from the fitted K-Means model')
    for j,k in enumerate(np.argsort(centers)):
        xs=measurements[fitted==k];ax.scatter(xs,np.zeros(len(xs)),s=170,color=PALETTE[j],marker=['o','^'][j],edgecolors=INK,linewidths=.7,label=f'Group near {centers[k]:g}')
        ax.scatter([centers[k]],[.17],s=200,color=PALETTE[j],marker='D',edgecolors=INK,linewidths=1)
        ax.annotate(f'Center = {centers[k]:g}',(centers[k],.17),xytext=(0,13),textcoords='offset points',ha='center',fontsize=15)
    ax.set_xlim(-1,11);ax.set_ylim(-.19,.47);ax.set_xticks(range(0,11));ax.set_yticks([]);ax.set_xlabel('Measurement (common units)');ax.grid(axis='x',alpha=.3)
    ax.legend(loc='upper center',ncol=2,frameon=False)
    source_note(fig,'Diamonds mark centers. Vertical offsets only separate symbols; they encode no quantity.')
    add('12-unsupervised-learning/01-clustering/figures/12-1-measurements.png',fig,{'measurements':measurements.tolist(),'centers':centers.tolist(),'fitted_groups':fitted.tolist(),'query':ns['query'],'query_center':float(centers[ns['assigned']])},[src],['Actual fit-input literal is extracted from the authoritative program AST','Centers and membership come from the executed model','Vertical offsets are explicitly decorative and do not suggest a second variable'])
    ns,src,_=execute('19-time-series-analysis-and-forecasting/backtest.py')
    errors={name:[float(np.mean(col)) for col in zip(*rows)] for name,rows in ns['errors'].items()};assert all(len(rows)==7 for rows in ns['errors'].values())
    assert math.isclose(errors['naive'][1],errors['seasonal'][1])
    fig,ax=chart('Compare forecast error by horizon','Seven rolling origins; only information available at each origin is used')
    markers=['o','s','^','D'];styles=['-','--','-.',':']
    for i,(name,values) in enumerate(errors.items()):
        ax.plot([1,2],values,label=name.title(),color=PALETTE[i],marker=markers[i],linestyle=styles[i],markersize=12 if i==0 else 8,markerfacecolor='white' if i==0 else PALETTE[i],linewidth=2.8)
    ax.set_xlim(.85,2.15);ax.set_ylim(0,8.3);ax.set_xticks([1,2],['1 step','2 steps']);ax.set_xlabel('Forecast horizon');ax.set_ylabel('MAE (sales units)');ax.legend(ncol=2,loc='upper right',frameon=True)
    source_note(fig,'At 2 steps, naive and seasonal coincide. Lines connect the two measured horizons only.')
    add('19-time-series-analysis-and-forecasting/figures/forecast-horizons.png',fig,{'sales':ns['sales'],'origins':7,'horizons':[1,2],'mae_by_method':errors},[src],['MAE is averaged from actual rolling-origin errors for each method and horizon','Only the two evaluated horizons are shown','Markers and line patterns distinguish series when colors are unavailable'])
    ns,src,_=execute('20-natural-language-processing-nlp/06-evaluation/examples/20-6.py')
    gold=next(iter(ns['gold']));prediction=ns['query'];assert gold==(0,8,'PER') and prediction==(0,3,'PER')
    fig=plt.figure(figsize=(8.5,5.8));ax=fig.add_axes([.09,.17,.87,.58]);ax.set_xlim(-.4,17.4);ax.set_ylim(-.7,2.6);ax.axis('off')
    fig.text(.09,.94,'An entity must match the full span',fontsize=21,fontweight='bold');fig.text(.09,.86,'Character offsets are half-open: start included, end excluded',fontsize=14,color=GRAY)
    text='Ada Lane met Acme'
    for i,char in enumerate(text):
        ax.text(i+.5,2.15,char if char!=' ' else '\u00b7',ha='center',va='center',fontsize=18,fontfamily='DejaVu Sans Mono')
        ax.text(i,2.55,str(i),ha='center',va='center',fontsize=10,color=GRAY)
    ax.text(17,2.55,'17',ha='center',va='center',fontsize=10,color=GRAY)
    for y,span,color,label,hatch in [(1.15,gold,TEAL,'Gold PER [0, 8)',''),(.2,prediction,ORANGE,'Predicted PER [0, 3)','//')]:
        start,end,_=span;ax.barh(y,end-start,left=start,height=.48,color=color,edgecolor=INK,hatch=hatch);ax.text(8.7 if end>3 else 3.7,y,label,va='center',fontsize=15)
    source_note(fig,'The prediction misses Lane. Exact entity scoring gives 0 true positives, 1 FP and 1 FN.')
    add('20-natural-language-processing-nlp/06-evaluation/figures/entity-boundary.png',fig,{'text':text,'gold':list(gold),'prediction':list(prediction),'entity_tp':ns['tp'],'entity_fp':len(ns['predicted'])-ns['tp'],'entity_fn':len(ns['gold'])-ns['tp']},[src],['Exact executed character offsets and type are used','Half-open intervals are stated explicitly','Spaces are drawn as dots only to make boundaries visible'])
    # These retained supplementary assets have no live Markdown inbound links.
    lesson='32-getting-started-from-zero/01-files-and-folders/01-open-and-save.md';lesson_text=(ROOT/lesson).read_text(encoding='utf-8-sig');assert 'examples/hello.py' in lesson_text and 'I can run Python' in lesson_text
    fig=plt.figure(figsize=(8,6));ax=fig.add_axes([.06,.08,.88,.84]);ax.axis('off');ax.set_xlim(0,1);ax.set_ylim(0,1)
    fig.text(.07,.96,'Find the saved Python file',fontsize=23,fontweight='bold',va='top')
    boxes=[(.05,.71,.88,.15,'Course folder',BLUE),(.13,.49,.8,.15,'examples (folder)',TEAL),(.21,.27,.72,.15,'hello.py (Python file)',PURPLE)]
    for x,y,w,h,label,color in boxes:
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.012,rounding_size=.018',facecolor=color,edgecolor='none'))
        ax.text(x+.04,y+h/2,label,va='center',fontsize=21,color='white',fontweight='bold')
    ax.annotate('',xy=(.15,.66),xytext=(.15,.70),arrowprops={'arrowstyle':'->','color':GRAY,'linewidth':2})
    ax.annotate('',xy=(.23,.44),xytext=(.23,.48),arrowprops={'arrowstyle':'->','color':GRAY,'linewidth':2})
    ax.text(.05,.12,'From the course folder, after Python setup',fontsize=14,color=GRAY)
    ax.text(.05,.02,'python examples/hello.py',fontsize=20,fontfamily='DejaVu Sans Mono',bbox={'boxstyle':'round,pad=.45','facecolor':'#FFF0D9','edgecolor':ORANGE})
    add('32-getting-started-from-zero/figures/files.png',fig,{'folders':['Course folder','examples'],'file':'hello.py','relative_path':'examples/hello.py','command':'python examples/hello.py'},[{'path':lesson,'sha256':sha256((ROOT/lesson).read_bytes()).hexdigest(),'source_kind':'Declared file/path teaching contract'}],['Diagram depicts logical folder containment, not an operating-system screenshot','The same saved relative path appears in the run command','Setup is explicitly required before running the command'])
    ns,src,_=execute('examples/first_run.py');orders=ns['orders'];values=[row[1] for row in orders];assert values==[1,2,3,4,5]
    fig,ax=chart('Count the items already known','Five synthetic orders; inputs are available when each order is submitted')
    bars(ax,[row[0] for row in orders],values,[TEAL]*5,[str(v) for v in values]);ax.set_ylim(0,6);ax.set_ylabel('Items per order');ax.set_xlabel('Order');ax.set_yticks(range(7))
    source_note(fig,'These bars show inputs only. The lesson table supplies later outcomes and rule predictions.')
    add('32-getting-started-from-zero/figures/orders.png',fig,{'orders':[list(row) for row in orders],'plotted_items':values},[src],['Uses the actual five-order fixture from first_run.py','No later outcome is encoded as an input','Bar heights start at zero and show integer item counts'])
    ns,src,_=execute('33-math-bridge/04-trigonometry-complex/examples/33.4.1.py');times=ns['times'];values=ns['values'];assert ns['amplitude']==2 and ns['frequency']==1 and ns['phase']==0
    smooth=np.linspace(0,1,401);curve=[ns['amplitude']*math.sin(2*math.pi*ns['frequency']*t+ns['phase']) for t in smooth]
    fig,ax=chart('Read one complete sine-wave cycle','Amplitude = 2 signal units; frequency = 1 Hz; phase = 0 radians')
    ax.plot(smooth,curve,color=BLUE,linewidth=3,label='Declared sine function');ax.scatter(times,values,color=ORANGE,edgecolor=INK,s=100,zorder=3,label='Five program samples')
    for t,v in zip(times,values):
        ax.annotate(f'{round(v):d}',(t,v),xytext=(0,11 if v>=-.01 else -23),textcoords='offset points',ha='center',fontsize=15,fontweight='bold')
    ax.axhline(0,color=GRAY,linewidth=.9);ax.set_xlim(-.04,1.04);ax.set_ylim(-2.8,3);ax.set_xticks(times);ax.set_xlabel('Time (seconds)');ax.set_ylabel('Signal (units)');ax.legend(loc='upper right',frameon=True,fontsize=11)
    source_note(fig,'One cycle takes 1 second. The smooth curve is the formula; markers are the five sampled values.')
    add('33-math-bridge/04-trigonometry-complex/figures/signal.png',fig,{'amplitude':ns['amplitude'],'frequency_hz':ns['frequency'],'phase_radians':ns['phase'],'times_seconds':times,'sample_values':values,'period_seconds':1/ns['frequency']},[src],['Exact sample values come from the executed script','Axes state seconds and signal units','The continuous formula is distinguished from the five measured sample locations'])
    ns,src,rows=execute('38-research-and-experimental-practice/ablation.py',capture_ablation=True)
    assert [row['seed'] for row in rows]==list(range(8));matrix=np.array([row['errors'] for row in rows]);differences=matrix[:,1]-matrix[:,0];assert np.allclose(differences,ns['differences'])
    fig,ax=chart('Pair the same rows within each seed',f'24 training and 80 held-out rows per seed; mean MSE change = {np.mean(differences):+.4f}')
    ax.plot(range(8),matrix[:,0],color=BLUE,marker='o',linewidth=2.8,label='Base features')
    ax.plot(range(8),matrix[:,1],color=ORANGE,marker='s',linestyle='--',linewidth=2.8,label='Extra noise sensor')
    ax.set_xticks(range(8));ax.set_xlabel('Random seed');ax.set_ylabel('Held-out mean squared error');ax.set_ylim(.85,1.42);ax.legend(loc='upper right',frameon=True)
    source_note(fig,f'Positive change means worse error. The extra sensor harms {sum(differences>0)} of 8 seeds; no universal gain is shown.')
    add('38-research-and-experimental-practice/figures/ablation-by-seed.png',fig,{'seeds':list(range(8)),'base_and_expanded_mse':matrix.tolist(),'paired_differences':differences.tolist(),'mean_paired_change':float(np.mean(differences)),'seeds_harmed':int(sum(differences>0))},[src],['Capture exact errors from the unmodified authoritative script immediately before differences.append','Pairing preserves identical rows within each seed','The vertical axis is MSE, not a feature coefficient or a significance measure'])
    return results


def same_data(first,second):
    if isinstance(first,dict):
        return isinstance(second,dict) and set(first)==set(second) and all(same_data(v,second[k]) for k,v in first.items())
    if isinstance(first,list):
        return isinstance(second,list) and len(first)==len(second) and all(same_data(a,b) for a,b in zip(first,second))
    if isinstance(first,(int,float)) and isinstance(second,(int,float)):
        return math.isclose(first,second,rel_tol=1e-9,abs_tol=1e-10)
    return first==second


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--write',action='store_true');parser.add_argument('--exact-render',action='store_true',help='Also require byte-identical regeneration in the recorded rendering environment');args=parser.parse_args()
    rows=build();assert len(rows)==10 and len({row['path'] for row in rows})==10
    old=json.loads(EVIDENCE.read_bytes()) if EVIDENCE.exists() else None
    known={row['path']:row for row in old['figures']} if old else {};records=[]
    for row in rows:
        fig=row['figure'];fig.canvas.draw();renderer=fig.canvas.get_renderer()
        for text in fig.findobj(matplotlib.text.Text):
            if not text.get_visible() or not text.get_text().strip():continue
            box=text.get_window_extent(renderer)
            if not box.width or not box.height:continue
            assert box.x0>=-1 and box.y0>=-1 and box.x1<=fig.bbox.width+1 and box.y1<=fig.bbox.height+1,('Clipped figure text',row['path'],text.get_text(),list(box.bounds))
        buf=BytesIO();row['figure'].savefig(buf,format='png',dpi=160,metadata={'Title':row['path'].split('/')[-1],'Description':'Reproducible supplementary course figure. See evidence/supplementary-figure-provenance07.json.'});plt.close(row.pop('figure'));rendered=buf.getvalue()
        image=Image.open(BytesIO(rendered));assert image.width>=1200 and image.height>=900;image.verify()
        path=ROOT/row['path'];before=sha256(path.read_bytes()).hexdigest()
        if args.write:path.write_bytes(rendered)
        else:
            assert sha256(path.read_bytes()).hexdigest()==known[row['path']]['sha256'],('Published PNG changed outside the renderer',row['path'])
            if args.exact_render:assert path.read_bytes()==rendered,('Published figure differs from exact current source rendering',row['path'])
            assert same_data(known[row['path']]['data'],row['data']),('Measured source data changed',row['path'])
            assert known[row['path']]['sources']==row['sources'],('Authoritative source or output changed',row['path'])
        row.update(sha256=sha256(rendered).hexdigest(),previous_sha256=known.get(row['path'],{}).get('previous_sha256',before),width=image.width,height=image.height)
        records.append(row)
    report={'method':'Matplotlib redraw from unchanged authoritative script data or explicitly declared instructional file-path contract. Verification replays numeric data with a relative tolerance of 1e-9 and absolute tolerance of 1e-10 and checks current PNG hashes. Optional --exact-render also requires byte-identical rendering in the recorded environment.','role':'Supplementary scientific figure author','platform':platform.platform(),'count':len(records),'versions':{name:importlib.metadata.version(name) for name in ['numpy','matplotlib','Pillow','scikit-learn']},'renderer':{'path':'tools/render_supplementary_figures.py','sha256':sha256(Path(__file__).read_bytes()).hexdigest()},'figures':records}
    if args.write:EVIDENCE.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('PASS10 supplementary figures, authoritative source execution, semantic contracts, text bounds and published PNG integrity'+('; exact byte-for-byte regeneration' if args.exact_render else ''))

if __name__=='__main__':main()
