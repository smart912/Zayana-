import sys
from art2 import ANIMALS, draw_animal
cells = "".join(f'<div><svg viewBox="0 0 1000 1000" width="300" height="300">{draw_animal(fn)}</svg><p>{i+1}. {n}</p></div>' for i,(n,fn) in enumerate(ANIMALS))
open(sys.argv[1],"w").write(f'<html><body style="margin:0;display:grid;grid-template-columns:repeat(6,300px);font:16px sans-serif">{cells}</body></html>')
