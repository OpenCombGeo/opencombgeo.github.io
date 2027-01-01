"""Short-graph schematic; coordinates in points, not a realization."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
import subprocess
c=Canvas('figure-1.pdf',pagesize=(420,154),invariant=1)
ink,blue,red,green=map(HexColor,('#333a42','#2263a4','#ab4141','#007664'))
c.setFillColorRGB(1,1,1);c.rect(0,0,420,154,fill=1,stroke=0)
c.setLineCap(1); c.setLineWidth(2.4); c.setStrokeColor(ink)
for y in [126,77,28]:c.line(110,y,310,y)
c.setStrokeColor(blue);c.setLineWidth(2);c.line(110,126,110,28)
c.setStrokeColor(green);c.bezier(310,126,404,126,404,28,310,28)
c.setStrokeColor(red);c.setDash(5,4);c.bezier(110,126,16,126,16,28,110,28)
c.setDash();c.setFillColorRGB(1,1,1);c.circle(39.5,77,8,fill=1,stroke=0)
for k in [-1,1]:c.line(34.5,77-5*k,44.5,77+5*k)
for x,t,col in [(72,'forbidden',red),(348,'possible',green)]:
 c.setFont('Helvetica',11);c.setFillColor(col)
 c.setFillColor(col);c.drawCentredString(x,55,t)
c.setFillColor(ink)
for y,t in [(126,'j'),(77,'i'),(28,'k')]:
 for x,a,s in [(110,91,'+'),(310,320,'−')]:
  c.circle(x,y,3.8,stroke=0,fill=1)
  y0=y+{126:11,77:0,28:-12}[y]
  c.setFont('Times-Italic',12);c.drawString(a,y0-4,t)
  c.setFont('Times-Roman',9);c.drawString(a+5,y0+1,s)
c.save()
subprocess.run(['pdftoppm','-png','-singlefile','-r','288','figure-1.pdf','figure-1'],check=True)
