from pathlib import Path
from lxml import html

root = Path(__file__).parent
grid = {(x,y) for x in range(-11,13) for y in range(-11,13)}
clique = {(x,y) for x,y in grid if -16 <= x+y <= 17}
assert len(clique) == 527
assert len(grid-clique) == 49
f = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="420" viewBox="0 0 800 420" role="img" aria-labelledby="title description">',
'<title id="title">A 527-point clique cut from a square lattice</title>',
'<desc id="description">A 24 by 24 lattice grid with two clipped corners. The remaining 527 points form a clique. The removed points are hollow.</desc>',
'<rect width="800" height="420" rx="20" fill="#eef5ef"/>',
'<text x="425" y="115" font-family="system-ui,sans-serif" fill="#174a39" font-size="29" font-weight="650">527 points</text>',
'<text x="425" y="158" font-family="system-ui,sans-serif" fill="#335b4d" font-size="21">A 24 by 24 grid</text>',
'<text x="425" y="190" font-family="system-ui,sans-serif" fill="#335b4d" font-size="21">with two clipped corners.</text>',
'<text x="425" y="251" font-family="system-ui,sans-serif" fill="#335b4d" font-size="20">The same number of colors</text>',
'<text x="425" y="281" font-family="system-ui,sans-serif" fill="#335b4d" font-size="20">is sufficient throughout</text>',
'<text x="425" y="311" font-family="system-ui,sans-serif" fill="#174a39" font-size="21">33/√2 ≤ r &lt; 24.</text>']
def transform(p):
 x,y=p
 return (210+13*(x-.5),210-13*(y-.5))
outline = [(-11.5,-5.5),(-5.5,-11.5),(12.5,-11.5),(12.5,5),(5,12.5),(-11.5,12.5)]
f += ['<polygon fill="#fcfdfb" stroke="#639a82" stroke-width="2.5" points="'+' '.join(f'{x},{y}' for x,y in map(transform,outline))+'"/>']
for p in sorted(grid):
 x,y=transform(p)
 style='fill="#216449"' if p in clique else 'fill="none" stroke="#9caaa3" stroke-width="1"'
 f.append(f'<circle cx="{x}" cy="{y}" r="2.2" {style}/>')
f.append('</svg>')
(root/'cover.svg').write_text('\n'.join(f)+'\n')
def html_fix():
 page = root/'paper.html'
 h=html.fragment_fromstring(page.read_text(),create_parent='div')
 for m in h.xpath('//*[local-name()="math"]'):
  txt=''.join(m.xpath('.//*[local-name()="annotation"]/text()'))
  for label in ('hex','facets'):
   if txt.startswith('\\label{'+label+'}'):
    m.getparent().set('id',label)
 for fig in h.xpath('.//figure[@id="fig:hex"]'):
  for block in fig.xpath('./div[@class="picture"]'):
   fig.remove(block)
  fig.insert(0,html.Element('img', src='cover.svg',alt='The 527-point grid clique with two corners removed.',width='800',height='420'))
 ids=h.xpath('.//*[@id]/@id')
 assert len(ids)==len(set(ids))
 assert all(a[1:] in ids for a in h.xpath('.//a/@href') if a.startswith('#'))
 assert len(h.xpath('//*[local-name()="math"]')) >= 185
 page.write_text(''.join(html.tostring(x,encoding='unicode') for x in h)+'\n')
if (root/'paper.html').exists(): html_fix()
