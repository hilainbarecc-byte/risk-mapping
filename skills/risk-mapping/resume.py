"""Reopen a numeric checkpoint without embedding any user text."""
import re,sys
from pathlib import Path
def render(code):
    if not re.fullmatch(r'RM3-[0-9]{156}',code):
        raise ValueError('Invalid checkpoint length')
    digits=code[4:]
    if sum((j+1)*int(x) for j,x in enumerate(digits[:-3]))%997!=int(digits[-3:]):
        raise ValueError('Incomplete checkpoint')
    for j in range(45):
        f,p,r=map(int,digits[3*j:3*j+3])
        if f>8 or r>8 or p>5 or (p and (j>=31 or f not in [2,3,4,8])):
            raise ValueError('Invalid observation')
    if int(digits[151:153])>44 or any(int(x)>limit for x,limit in zip(digits[135:151],[3]*6+[4]+[1]*8+[0])):
        raise ValueError('Invalid assessment')
    html=Path(__file__).with_name('mapping.html').read_text()
    assert html.count("const savedChat=''")==1
    return html.replace("const savedChat=''","const savedChat='"+code+"'")
if __name__=='__main__':
    Path(sys.argv[2]).write_text(render(sys.argv[1]))
