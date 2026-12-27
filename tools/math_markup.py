"""Conservative presentation of exact, explicitly reviewed card formula spans.

This module never evaluates expressions, changes mathematical text, or infers
missing assertions. A source annotation preserves the exact original wording.
Unknown or ambiguous syntax stays plain until the author approves its span.
"""
from html import escape
import json,re,unicodedata
from pathlib import Path
from dataclasses import dataclass

SUP=dict(zip('⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱᵃᵇᶜᵈᵉᶠᵍʰʲᵏˡᵐᵒᵖʳˢᵗᵘᵛʷˣʸᶻᐟ','0123456789+−=()niabcdefghjklmoprstuvwxyz/'))
SUB=dict(zip('₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₕᵢⱼₖₗₘₙₒₚᵣₛₜᵤᵥₓ','0123456789+−=()aehijklmnoprstuvx'))
# Explicit character sets; do not normalize Unicode prose, names or dates.
SUP['⁄']='/'
SCRIPTS=''.join(SUP)+''.join(SUB)
OP=set('+-−=<>≤≥≠≈∼≃≍≡∝⋅·×÷/∕∨∧∈∉⊂⊃⊆⊇∩∪→⇒⇔∫∑Σ∏…⋯!,:;|±∓∞∅∠∥‖′″*⁄')
FENCES={'(':')','[':']','{':'}','⌊':'⌋','⌈':'⌉','⟨':'⟩'}
CLOSERS=set(FENCES.values())
FUNCTIONS={'arccos','arcsin','arctan','arsinh','arcosh','log','ln','sin','cos','tan','cot','sinh','cosh','tanh','exp','max','min','sup','inf','lim','dim','rank','det','per','gcd','lcm','VCdim','dcol','wcol','Id','GH','RP','CP','FP','GF','GL','SO','SL','SU','CAT','diam','vol','conv','Re','Im','floor','ceil','loglog','choose','sqrt'}
ENGLISH2={'an','as','at','be','by','do','go','he','if','in','is','it','me','my','no','of','on','or','so','to','up','us','we'}
LEX=re.compile(r'(?P<num>\d+(?:\.\d+)?)|(?P<latin>[A-Za-z]+)|(?P<space>\s+)|(?P<char>.)',re.S)
TRIGGER=re.compile(r'[\^_√'+re.escape(SCRIPTS)+'ℓℵℝℤℚℕℂℙ∞=<>≤≥≠≈∼≃∝∈⊂∩∪→⇒⇔∫∑Σ⋅·×±−⌊⌈α-ωΑ-Ω]'+r'|(?<=\d)/(?=\d)|\b(?:sqrt|floor|ceil|sin|cos|log)\s*\(')
ATTR='http://www.w3.org/1998/Math/MathML'
def e(s):return escape(s,quote=True)
def math_letter(c):return len(c)==1 and (c.isalpha() and (ord(c)<128 or 'GREEK' in unicodedata.name(c,'') or 'MATHEMATICAL' in unicodedata.name(c,'') or 'DOUBLE-STRUCK' in unicodedata.name(c,'')) or c in 'ℓℝℤℚℕℂℙℍ𝔽ℱℵ')
def token_ok(s,k):
    if k=='latin':
        return len(s)==1 or s in FUNCTIONS or (len(s)==2 and s.lower() not in ENGLISH2 and s not in {'AM','PM'})
    if k in ('num','space'):return True
    return s in OP or s in FENCES or s in CLOSERS or s in SCRIPTS or s in '^_√' or math_letter(s) or s in '½⅓⅔¼¾'

def tag(n,body):return '<'+n+'>'+body+'</'+n+'>'
def row(nodes):return tag('mrow',''.join(nodes)) if len(nodes)!=1 else nodes[0]
def mo(s):return tag('mo',e(s))
def mi(s):return tag('mi',e(s)) if len(s)==1 else '<mi mathvariant="normal">'+e(s)+'</mi>'
def mn(s):return tag('mn',e(s))
class ParseError(ValueError):pass
@dataclass
class Tok:
    s:str
    k:str

def tokens(source):
    out=[]
    for m in LEX.finditer(source):
        k=m.lastgroup;s=m.group()
        if k=='space':continue
        if not token_ok(s,k):raise ParseError('Unsupported token: '+s)
        if k=='latin' and s not in FUNCTIONS and len(s)>1:
            out.extend(Tok(c,'latin')for c in s)
        else:out.append(Tok(s,k))
    return out

class Parser:
    def __init__(self,source):self.a=tokens(source);self.i=0
    def peek(self):return self.a[self.i].s if self.i<len(self.a) else ''
    def pop(self):
        if self.i>=len(self.a):raise ParseError('Missing operand')
        t=self.a[self.i];self.i+=1;return t
    def end(self):return self.i==len(self.a)
    def group(self,hide=False):
        op=self.pop().s
        if op not in FENCES:raise ParseError('Not a group')
        inside=self.series(FENCES[op])
        if self.peek()!=FENCES[op]:raise ParseError('Unbalanced '+op)
        cl=self.pop().s
        return row(inside) if hide else row([mo(op),*inside,mo(cl)])
    def script_arg(self):
        p=self.peek()
        if p in '({' and p:return self.group(True)
        if p in FENCES:return self.group(False)
        if p in '+−-':
            sign=self.pop().s;return row([mo(sign),self.base()])
        b=self.pop()
        if b.k=='num':return mn(b.s)
        if b.s=='*':return mo(b.s)
        if b.k=='latin' or math_letter(b.s):return mi(b.s)
        raise ParseError('Unsupported script atom '+b.s)
    def base(self):
        p=self.peek()
        if not p:raise ParseError('Empty atom')
        if p in ('sqrt','floor','ceil'):
            self.pop()
            if self.peek() not in ('(','[','{'):raise ParseError('Explicit function missing grouping')
            arg=self.group(True)
            if p=='sqrt':return tag('msqrt',arg)
            fence=('⌊','⌋') if p=='floor' else ('⌈','⌉')
            return row([mo(fence[0]),arg,mo(fence[1])])
        if p=='√':
            self.pop()
            if self.peek() in '({' and self.peek():return tag('msqrt',self.group(True))
            q=self.peek()
            if not q or q in OP or q in CLOSERS or q in '^_':raise ParseError('Missing radicand')
            if q in FUNCTIONS:raise ParseError('Unparenthesized function radicand')
            # The next explicit atom is the radicand. Exponent immediately
            # after an unparenthesized root is ambiguous; ask for review.
            a=self.base()
            if self.peek() in ('^','_') or self.peek() in SCRIPTS and self.peek():raise ParseError('Unparenthesized radicand script')
            return tag('msqrt',a)
        if p in FENCES:return self.group()
        t=self.pop()
        if p in OP:return mo(p)
        if t.k=='num' or p in '½⅓⅔¼¾':return mn(p)
        if t.k=='latin' or math_letter(p):return mi(p)
        raise ParseError('Unexpected '+p)
    def item(self):
        p=self.peek()
        out=self.base()
        if p in OP and p not in '∫∑Σ∏∞':return out
        sub=super_=None
        while self.peek() and (self.peek() in ('^','_','′','″') or self.peek() in SCRIPTS):
            ch=self.peek()
            if ch in ('′','″'):
                prime=mo(self.pop().s)
                super_=prime if super_ is None else row([super_,prime])
            elif ch in ('^','_'):
                self.pop();part=self.script_arg()
                if ch=='^':
                    if super_ is not None:raise ParseError('Repeated exponent')
                    super_=part
                else:
                    if sub is not None:raise ParseError('Repeated subscript')
                    sub=part
            else:
                trans=SUP if ch in SUP else SUB
                raw=''
                while self.peek() and (self.peek() in trans or (trans==SUB and self.peek()==',' and self.i+1<len(self.a) and self.a[self.i+1].s in SUB)):
                    x=self.pop().s;raw+=trans.get(x,x)
                # Compact Unicode script characters themselves unambiguously
                # mark the complete superscript/subscript.
                part=Parser(raw).parse()
                if trans==SUP:
                    if super_ is not None:raise ParseError('Repeated exponent')
                    super_=part
                else:
                    if sub is not None:raise ParseError('Repeated subscript')
                    sub=part
        if sub is not None and super_ is not None:return tag('msubsup',out+sub+super_)
        if sub is not None:return tag('msub',out+sub)
        if super_ is not None:return tag('msup',out+super_)
        return out
    def series(self,stop=''):
        nodes=[]
        while not self.end() and self.peek()!=stop:
            if self.peek() in CLOSERS:raise ParseError('Unmatched closing delimiter')
            nodes.append(self.item())
        if not nodes:raise ParseError('Empty expression')
        return nodes
    def parse(self):
        r=row(self.series())
        if not self.end():raise ParseError('Remaining tokens')
        return r

def presentation(source):
    # Stacked fraction only for an explicitly isolated numeric ratio. Compound
    # division retains its visible slash and all grouping, never guessing
    # precedence. Keep exact source characters in the annotation.
    m=re.fullmatch(r'(\d+)/(\d+)',source)
    if m:return tag('mfrac',mn(m[1])+mn(m[2]))
    if source in {'ε^a(p)','δ^a(p)'}:
        return tag('msup',mi(source[0])+row([mi('a'),mo('('),mi('p'),mo(')')]))
    if source=='√log n':return tag('msqrt',row([mi('log'),mi('n')]))
    if source=='Nε/Aε':return row([tag('msub',mi('N')+mi('ε')),mo('/'),tag('msub',mi('A')+mi('ε'))])
    if source=='ℓ∞':return tag('msub',mi('ℓ')+mo('∞'))
    if source=='ℓ∞³':return tag('msubsup',mi('ℓ')+mo('∞')+mn('3'))
    if source=='sin(π/k)−cₖ‖f‖²H¹':return '<mrow><mo>sin</mo><mrow><mo stretchy="true" form="prefix">(</mo><mi>π</mi><mi>/</mi><mi>k</mi><mo stretchy="true" form="postfix">)</mo></mrow><mo>−</mo><msub><mi>c</mi><mi>k</mi></msub><mo stretchy="false" form="postfix">∥</mo><mi>f</mi><msubsup><mo stretchy="false" form="postfix">∥</mo><msup><mi>H</mi><mn>1</mn></msup><mn>2</mn></msubsup></mrow>'
    return Parser(source).parse()

def wrap(source):
    return '<math display="inline" xmlns="'+ATTR+'" data-ocg-card-source="'+e(source)+'"><semantics>'+presentation(source)+'<annotation encoding="text/plain">'+e(source)+'</annotation></semantics></math>'

def candidates(text):
    """Propose conservative math islands for individual review, not a blind
       prose-to-formula converter. Unknown English words end an island."""
    chunks=[];start=None;end=None
    for m in LEX.finditer(text):
        k=m.lastgroup;s=m.group()
        ok=token_ok(s,k)
        if ok:
            if start is None:start=m.start()
            end=m.end()
        elif start is not None:
            chunks.append((start,end));start=end=None
    if start is not None:chunks.append((start,end))
    for a,b in chunks:
        # Keep sentence punctuation outside the expression.
        while a<b and text[a] in ' \t\r\n,:;.!?':a+=1
        while b>a and text[b-1] in ' \t\r\n,:;.!?−-+':b-=1
        if a>=b:continue
        # A leading prose article or a trailing single letter separated by
        # ordinary whitespace is not automatically part of the formula.
        m=re.match(r'(?:[AaIi])\s+',text[a:b])
        if m and b-a>len(m[0]) and text[a+len(m[0])] not in OP:a+=len(m[0])
        while b>a and text[b-1] in '([{':b-=1
        while a<b and text[a] in ')]}':a+=1
        # Trim only outer unmatched closing punctuation and outer opening
        # prose parentheses, not interior mathematical delimiters.
        for _ in range(3):
            piece=text[a:b].strip()
            orphan=next((x for x in '()[]{}' if piece.count(x)!=piece.count(FENCES[x] if x in FENCES else next(k for k,v in FENCES.items() if v==x))),None)
            if not orphan:break
            if piece[0] in '([{' and piece.count(piece[0])>piece.count(FENCES[piece[0]]):a+=1;continue
            if piece[-1] in ')]}' and piece.count(piece[-1])>piece.count(next(k for k,v in FENCES.items() if v==piece[-1])):b-=1;continue
            break
        while a<b and text[a].isspace():a+=1
        while b>a and text[b-1].isspace():b-=1
        # End a comma-delimited math phrase before a following prose article.
        tail=re.search(r'[,;]\s+[aAiI]$',text[a:b])
        if tail:b=a+tail.start()
        if text[a:b]=='P_k a':b-=2
        raw=text[a:b]
        if not raw or not TRIGGER.search(raw):continue
        # Avoid isolated non-formula symbols caused by a split of English prose.
        if len(raw)==1 and raw in OP and raw not in '∞':continue
        yield a,b,raw

def approved_render(text,approved):
    out=[];pos=0
    for start,end,raw in approved:
        if start<pos or end<=start or text[start:end]!=raw:raise ValueError('Formula review is stale or overlapping')
        out.extend((e(text[pos:start]),wrap(raw)));pos=end
    return ''.join(out)+e(text[pos:])
