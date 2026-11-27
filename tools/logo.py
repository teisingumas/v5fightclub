from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import sys
F=sys.argv[1]
def glyph(font,ch,box):
    gs=font.getGlyphSet(); name=font.getBestCmap()[ord(ch)]
    bp=BoundsPen(gs); gs[name].draw(bp); x0,y0,x1,y1=bp.bounds
    bx0,by0,bx1,by1=box
    sx=(bx1-bx0)/(x1-x0); sy=(by1-by0)/(y1-y0)
    pen=SVGPathPen(gs, ntos=lambda v: ('%.1f'%v).rstrip('0').rstrip('.'))
    tp=TransformPen(pen,(sx,0,0,-sy,bx0-x0*sx,by1+y0*sy))
    gs[name].draw(tp); return pen.getCommands()
A=TTFont(F+'/Anton.font'); P=TTFont(F+'/Poppins.font')
k=2.5
v5=glyph(A,'V',(50+k,53+k,156-k,217-k))+glyph(A,'5',(157+k,53+k,251-k,217-k))
d=[]
for ch,(a,b) in zip('FIGHT',[(309,337),(354,363),(381,424),(442,479),(496,534)]): d.append(glyph(P,ch,(a,60,b,107)))
for ch,(a,b) in zip('CLUB',[(306,349),(368,396),(413,450),(471,505)]): d.append(glyph(P,ch,(a,142,b,188)))
open(F+'/../gen/logo_v5.txt','w').write(v5);open(F+'/../gen/logo_txt.txt','w').write(''.join(d))
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 568 257"><rect width="568" height="257" fill="#111"/><g fill="#F3F2EE"><path d="{v5}" stroke="#F3F2EE" stroke-width="5" stroke-linejoin="miter"/><path d="{"".join(d)}"/></g></svg>'
open('/home/user/v5fightclub/img/logo.svg','w').write(svg)
print(len(''.join(d)))
