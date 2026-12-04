"""Independently exercise the plot theme's promise to preserve measurements."""
import hashlib
import json
from pathlib import Path
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

from visual_theme import style_figure

ROOT=Path(__file__).resolve().parents[1]

def array(value):
    value=np.asarray(value)
    return dict(shape=list(value.shape),dtype=str(value.dtype),values=value.tolist())

def state(fig):
    result=[]
    for ax in fig.axes:
        result.append(dict(
            xlim=list(ax.get_xlim()),ylim=list(ax.get_ylim()),
            xscale=ax.get_xscale(),yscale=ax.get_yscale(),
            xlabel=ax.get_xlabel(),ylabel=ax.get_ylabel(),
            # Layout may wrap a title, so normalize whitespace alone.
            title=' '.join(ax.get_title().split()),
            lines=[dict(x=array(a.get_xdata()),y=array(a.get_ydata()),label=a.get_label()) for a in ax.lines],
            collections=[dict(offsets=array(a.get_offsets()),values=None if a.get_array() is None else array(a.get_array()),label=a.get_label()) for a in ax.collections],
            patches=[dict(vertices=array(a.get_path().vertices),transform=array(a.get_patch_transform().get_matrix()),label=a.get_label()) for a in ax.patches],
            images=[dict(values=array(a.get_array()),extent=list(a.get_extent()),clim=list(a.get_clim()),origin=a.origin) for a in ax.images],
            texts=[(' '.join(t.get_text().split()),list(t.get_position())) for t in ax.texts],
            legend=[] if ax.get_legend() is None else [t.get_text() for t in ax.get_legend().get_texts()],
            xgrid=sorted({a.get_visible() for a in ax.get_xgridlines()}),ygrid=sorted({a.get_visible() for a in ax.get_ygridlines()})))
    return json.dumps(result,sort_keys=True,allow_nan=True)

def main():
    checked=[]
    for count in (1,2,4):
        fig,axes=plt.subplots(count,1,squeeze=False)
        for i,ax in enumerate(axes.flat):
            ax.plot([1,2,4],[.25,2,8],marker='o',label='Measured value')
            ax.scatter([1,3],[.4,6],c=[2,7],label='Held-out observations')
            ax.bar([1.3,2.3],[2,3],width=.2,label='Counts')
            ax.set(xlabel='Time (seconds)',ylabel='Value (units)',title='Measured observations across the held-out interval')
            ax.set_xscale('log');ax.invert_yaxis();ax.grid(i%2==0);ax.legend()
            ax.text(2,1,'Reference = 1 unit')
        fig.canvas.draw();before=state(fig);style_figure(fig);fig.canvas.draw()
        assert state(fig)==before,('Theme changed data/units/scales/limits/labels',count)
        checked.append(dict(case='mixed_artists',axes=count));plt.close(fig)
    fig,ax=plt.subplots()
    ax.imshow([[1,2,3],[5,4,0]],vmin=0,vmax=5,extent=[0,3,-1,1],origin='lower')
    ax.set(xlabel='Column',ylabel='Row',title='Fixed matrix and color limits')
    fig.canvas.draw();before=state(fig);style_figure(fig);fig.canvas.draw()
    assert state(fig)==before,'Theme changed matrix values, extent or color limits'
    checked.append(dict(case='fixed_matrix',axes=1));plt.close(fig)
    print(json.dumps(dict(status='passed',cases=checked,theme_sha256=hashlib.sha256((ROOT/'tools/visual_theme.py').read_bytes()).hexdigest()),indent=2))

if __name__=='__main__':main()
