"""Write the printed integer data straight from the checked stand-alone input."""
from pathlib import Path
r=Path(__file__).resolve().parent
rows=(r.parent/'support'/'disks.txt').read_text().splitlines();assert int(rows[0])==10**31
lines=[r'\begin{center}',r'\begingroup\fontsize{8.5}{12.3}\selectfont\setlength{\tabcolsep}{2.65pt}',r'\begin{tabular}{@{}c r r r@{}}\hline',r'Disk & \(x\)-coordinate & \(y\)-coordinate & Radius\\ \hline']
for k,row in enumerate(rows[1:]):
 v=list(map(int,row.split()));assert len(v)==3
 lines.append(r'\textit{'+chr(97+k)+'} & '+' & '.join(r'\texttt{'+str(z)+'}' for z in v)+r'\\')
lines+=[r'\hline\end{tabular}\endgroup',r'\end{center}']
(r/'disk-data.tex').write_text('\n'.join(lines)+'\n')
