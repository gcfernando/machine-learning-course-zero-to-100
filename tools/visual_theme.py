"""Data-preserving Matplotlib presentation shared by native course plots."""
from math import ceil
import textwrap
import numpy as np
from matplotlib.colors import to_rgba
from matplotlib.text import Text

VERSION = "course-visual-07-v3"
INK = "#172942"
GRID = "#c5d5e4"
PALETTE = ["#126a91", "#b85c00", "#6e4aa0", "#087f71", "#a83f58", "#5c6878"]


def _neutral_text(artist):
    rgb=to_rgba(artist.get_color())[:3]
    if max(rgb)-min(rgb)<.06 and max(rgb)<.55:
        artist.set_color(INK)


def _heatmap_text(axis, artist):
    if not axis.images or artist.get_transform()!=axis.transData:return
    x,y=artist.get_position()
    for image in axis.images:
        values=np.asarray(image.get_array())
        if values.ndim!=2:continue
        left,right,bottom,top=image.get_extent()
        if not min(left,right)<=x<=max(left,right) or not min(bottom,top)<=y<=max(bottom,top):continue
        col=int((x-left)/(right-left)*values.shape[1])
        row=int(((y-top)/(bottom-top) if image.origin=='upper' else (y-bottom)/(top-bottom))*values.shape[0])
        row=min(values.shape[0]-1,max(0,row));col=min(values.shape[1]-1,max(0,col))
        rgb=image.cmap(image.norm(values[row,col]))[:3]
        lum=sum(weight*(channel/12.92 if channel<=.04045 else ((channel+.055)/1.055)**2.4) for weight,channel in zip([.2126,.7152,.0722],rgb))
        artist.set_color('#ffffff' if lum<.38 else INK)
        artist.set_fontweight('bold')


def _refresh_uniform_colors(axis):
    # Keep genuinely distinct series/classes distinct. Restyle the old common
    # muted-teal template only when its artists all share one color.
    objects=[]
    for line in axis.lines:
        objects.append((line,to_rgba(line.get_color()),'line'))
    for patch in axis.patches:
        if patch.get_facecolor()[3]>0:objects.append((patch,patch.get_facecolor(),'patch'))
    for collection in axis.collections:
        colors=collection.get_facecolors()
        if len(colors) and np.allclose(colors,colors[0]):objects.append((collection,tuple(colors[0]),'collection'))
    unique={tuple(round(float(c),4) for c in color) for _,color,_ in objects}
    if len(unique)!=1:return
    red,green,blue,alpha=next(iter(unique))
    old_uniform_teal=green>red*1.12 and blue>red*1.12 and abs(green-blue)<.18
    old_default_blue=abs(red-.1216)<.02 and abs(green-.4667)<.02 and abs(blue-.7059)<.02
    if not(old_uniform_teal or old_default_blue):return
    replacement='#007f82' if old_uniform_teal else PALETTE[0]
    for artist,_,kind in objects:
        if kind=='line':artist.set_color(replacement)
        else:artist.set_facecolor(replacement)
    legend=axis.get_legend()
    if legend:
        for handle in legend.legend_handles:
            if hasattr(handle,'set_color'):handle.set_color(replacement)
            elif hasattr(handle,'set_facecolor'):handle.set_facecolor(replacement)


def style_figure(figure):
    """Change typography/layout/color, retaining data, scales and class meanings."""
    axes=[a for a in figure.axes if a.get_visible() and not hasattr(a,'_colorbar') and a.get_label()!='<colorbar>']
    count=max(1,len(axes));rows=columns=1
    positions=[a.get_position() for a in axes]
    for axis in axes:
        spec=axis.get_subplotspec() if hasattr(axis,'get_subplotspec') else None
        if spec is not None:
            r,c=spec.get_topmost_subplotspec().get_gridspec().get_geometry();rows=max(rows,r);columns=max(columns,c)
    if rows==columns==1 and len(axes)>1:
        columns=len({round(p.x0,2) for p in positions});rows=ceil(len(axes)/columns)
    legend_rows=max([ceil(len(a.get_legend().get_texts())/2) for a in axes if a.get_legend()] or [0])
    width=8.2 if columns==1 else 6.0*columns
    height=max(5.3,4.7*rows)+.55*legend_rows
    figure.set_size_inches(width,height,forward=True);figure.set_facecolor('#ffffff')
    for text in figure.findobj(match=Text):
        text.set_fontfamily('DejaVu Sans');text.set_fontsize(15 if count==1 else 13);_neutral_text(text)
    for axis in axes:
        axis.set_facecolor('#ffffff')
        axis.tick_params(axis='both',which='major',labelsize=15 if count==1 else 13,length=6,width=1.1,colors=INK,pad=8)
        axis.xaxis.label.set_fontsize(16 if count==1 else 14);axis.yaxis.label.set_fontsize(16 if count==1 else 14)
        axis.xaxis.labelpad=12;axis.yaxis.labelpad=12
        title=axis.get_title()
        if title and '$' not in title:title='\n'.join(textwrap.wrap(title,width=40 if count==1 else 32,break_long_words=False,break_on_hyphens=False))
        axis.set_title(title,fontsize=19 if count==1 else 17,fontweight='bold',color=INK,pad=16)
        for spine in axis.spines.values():spine.set_color('#74879b');spine.set_linewidth(1)
        for line in axis.get_xgridlines()+axis.get_ygridlines():line.set_color(GRID);line.set_linewidth(.8);line.set_alpha(.75)
        for line in axis.lines:
            line.set_linewidth(max(2.2,line.get_linewidth()))
            if line.get_marker() not in {None,'None','',' '}:line.set_markersize(max(7,line.get_markersize()))
        tick_text = [label.get_text() for label in axis.get_xticklabels()]
        if tick_text and any(len(label) > 10 for label in tick_text):
            # Keep each category attached to its original position.
            from matplotlib.ticker import FixedLocator
            if isinstance(axis.xaxis.get_major_locator(), FixedLocator):
                limit = min(23, max(9, int((width / columns) * 9 / len(tick_text))))
                wrapped = ["\n".join(textwrap.wrap(label, width=limit, break_long_words=False,
                                                   break_on_hyphens=False)) for label in tick_text]
                axis.set_xticklabels(wrapped, rotation=0, ha="center",
                                     fontsize=13 if count==1 else 12, color=INK)
        if not axis.axison:
            for i, label in enumerate(axis.texts):
                label.set_color(["#125c7f", "#754078", "#106859", "#874311"][i % 4])
                label.set_bbox(dict(boxstyle="round,pad=.32", edgecolor="none",
                                    facecolor=["#e8f4fa", "#f5edf7", "#e7f5ef", "#fff1df"][i % 4]))
        for text in axis.texts:
            _heatmap_text(axis, text)
            x, y = text.get_position()
            if axis.patches and isinstance(y,(int,float)) and y < 0:
                text.set_bbox(dict(facecolor="white", edgecolor="none", alpha=.92, pad=.5))
        _refresh_uniform_colors(axis)
        if axis.get_legend() is not None:
            # Give observations and predictions visibly different shapes and colors.
            for collection in axis.collections:
                label = collection.get_label()
                if label == "Training observations":
                    collection.set_edgecolor("#684784")
                    collection.set_facecolor("none")
                    collection.set_linewidth(1.7)
                elif label == "Frozen model predictions":
                    collection.set_edgecolor("#00736d")
                    collection.set_linewidth(1.8)
                if label in {"Training observations","Frozen model predictions"}:
                    collection.set_sizes([72])
        legend=axis.get_legend()
        if legend is not None:
            handles, labels = axis.get_legend_handles_labels()
            if not handles:
                handles=legend.legend_handles; labels=[t.get_text() for t in legend.get_texts()]
            axis.legend(handles,labels,loc='upper center',bbox_to_anchor=(.5,-.24),ncol=1 if max(map(len,labels),default=0)>20 else min(2,len(labels)),fontsize=12 if count==1 else 11,frameon=True,facecolor='#ffffff',edgecolor='#aebfd0',framealpha=.98)
    try:
        has_colorbar=any(hasattr(a,'_colorbar') or a.get_label()=='<colorbar>' for a in figure.axes)
        already_constrained=type(figure.get_layout_engine()).__name__=='ConstrainedLayoutEngine'
        if has_colorbar and not already_constrained:
            figure.set_layout_engine('tight');figure.get_layout_engine().set(pad=1.8,w_pad=1.8,h_pad=2.0)
        else:
            figure.set_layout_engine('constrained');figure.get_layout_engine().set(w_pad=.10,h_pad=.10,wspace=.10,hspace=.12)
    except (AttributeError,ValueError):figure.tight_layout(pad=1.8)
    return {'theme':VERSION,'axes':len(axes),'grid':[rows,columns],'inches':[width,height],'scope':'Presentation only; numeric artists, limits, distinct class assignments and scale visibility retained.'}
