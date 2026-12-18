"""Independent exact matrix oracle; exhaustive three/four-node experiment."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib, json, sys, platform, argparse
ROOT=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('nodes',type=int,choices=(3,4))
parser.add_argument('--source',type=Path,required=True,help='Directory containing pinned upstream push_sum.py')
parser.add_argument('--output',type=Path,default=Path('.'))
args=parser.parse_args()
SRC=args.source.resolve()
ROOT=args.output.resolve()
ROOT.mkdir(parents=True,exist_ok=True)
COMMIT='31a25e2038fe7c1e89965b9f1e69ca21f9af3a29'
EXPECTED_SHA256='1db48f98867196b4a06b88eddbe13304253e36007993b9267b3d4257e3f9b3f0'
if hashlib.sha256((SRC/'push_sum.py').read_bytes()).hexdigest()!=EXPECTED_SHA256:
 raise SystemExit('Upstream source hash mismatch; refusing execution')
if not __debug__:
 raise SystemExit('Run without -O: assertions validate the experiment')
sys.path.insert(0,str(SRC))
from push_sum import push_sum
n=args.nodes
horizon=12 if n==3 else 6
assert n in (3,4)
edges=[(i,j) for i in range(n) for j in range(n) if i!=j]
def connected(es):
 for start in range(n):
  seen={start}
  for _ in range(n): seen|={b for a,b in es if a in seen}
  if len(seen)!=n:return False
 return True
def multiply(a,b):
 return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
results={};max_delta=0.;calls=0
for mask in range(1<<len(edges)):
 es=[e for k,e in enumerate(edges) if mask>>k&1]
 if not connected(es):continue
 deg=[1+sum(a==j for a,b in es) for j in range(n)]
 M=[[F(int(i==j or (j,i) in es),deg[j]) for j in range(n)] for i in range(n)]
 P=[[F(int(i==j)) for j in range(n)] for i in range(n)]
 for t in range(1,horizon+1):
  P=multiply(M,P)
  coeff=[[v/sum(row) for v in row] for row in P]
  worst=max(sum(abs(v-F(1,n)) for v in row)/2 for row in coeff)
  observed=0.
  for xs in product((0,1),repeat=n):
   out=push_sum(dict(initial=list(xs),edges=list(map(list,es)),steps=t));calls+=1
   expected=[sum(v*x for v,x in zip(row,xs)) for row in coeff]
   delta=max(abs(float(v)-w) for v,w in zip(expected,out['estimates']))
   max_delta=max(max_delta,delta);assert delta<1e-12
   observed=max(observed,out['max_error'])
  assert abs(observed-float(worst))<1e-12
  results[mask,t]=worst
rows=[];counts=[]
for t in range(1,horizon+1):
 c=dict(steps=t,worse=0,equal=0,better=0)
 for mask,tt in results:
  if tt!=t:continue
  for k,e in enumerate(edges):
   if mask>>k&1:continue
   other=mask|(1<<k);a,b=results[mask,t],results[other,t]
   direction='worse' if b>a else 'better' if b<a else 'equal';c[direction]+=1
   rows.append(dict(mask=mask,added_edge=e,steps=t,before=str(a),after=str(b),direction=direction))
 counts.append(c)
summary=dict(commit=COMMIT,python=platform.python_version(),platform=platform.system(),source_sha256=hashlib.sha256((SRC/'push_sum.py').read_bytes()).hexdigest(),graphs=len(results)//horizon,calls=calls,max_float_discrepancy=max_delta,counts=counts,first_witness=next((x for x in rows if x['direction']=='worse'),None))
(ROOT/f'edge_results_n{n}.json').write_text(json.dumps(rows,indent=2)+'\n')
(ROOT/f'edge_summary_n{n}.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
