"""Note 50. Exact records, hidden reversals and films with matching laws."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
import json


def dec(x):
    return D(x.numerator)/D(x.denominator)


def show(x):
    return format(x if isinstance(x,D) else dec(x),".17g")


def contact(bits, transfer=True):
    a,b,*rest = bits
    x,y = a^b,a
    value,out = (x,y) if transfer else (y,x)
    bodies = tuple((u,u^value) for u in rest[:3])
    return bodies,(out,*rest[3:])


def undo(pair, transfer):
    bodies,debris = pair
    value, = {p^q for p,q in bodies}
    x,y = (value,debris[0]) if transfer else (debris[0],value)
    return y,y^x,*(u for u,v in bodies),*debris[1:]


def writing():
    all_inputs = list(product(range(2),repeat=8))
    laws = []
    changes = []
    for mode in (True,False):
        outputs = Counter()
        flips = 0
        for row in all_inputs:
            pair = contact(row,mode)
            outputs[pair] += 1
            assert undo(pair,mode)==row
            other = contact((row[0],1-row[1],*row[2:]),mode)
            assert all((p^q)==(row[0]^row[1] if mode else row[0]) for p,q in pair[0])
            flips += all(a!=b for a,b in zip(pair[0],other[0]))
        assert len(outputs)==256
        laws.append(outputs)
        changes.append(flips)
    assert laws[0]==laws[1] and changes==[256,0]
    # Assign unused input alternatives to distinct malformed rows when
    # space for the expelled information is limited.
    packing = []
    for w in (4,8,12,16):
        targets = {x:[] for x in range(2)}
        rest = []
        for y,z in product(product(range(4),repeat=3),range(w)):
            reads = {(v//2)^(v%2) for v in y}
            if len(reads)==1:
                targets[next(iter(reads))].append((y,z))
            else:
                rest.append((y,z))
        table = {}
        correct = 0
        for row in all_inputs:
            x = row[0]^row[1]
            group = targets[x] if targets[x] else rest
            table[row] = group.pop()
            correct += all(((v//2)^(v%2))==x for v in table[row][0])
        assert len(set(table.values()))==256 and correct==16*w
        packing.append([w,correct])
    return dict(letters=len(laws[0]),controlled_changes=changes,packing=packing)


def exits(H,transmission):
    """Solve the two-sided hitting problem by propagating affine data.
    right[i] and left[i] fix the incoming velocity at station i.
    """
    # left[0]=0. Treat right[1] as a variable. Propagate to right[H]=1.
    a,b = F(1),F(0)
    p,q = F(0),F(0)
    right = [(a,b)]
    left = [(p,q)]
    for t in transmission:
        a,b = (a-(1-t)*p)/t,(b-(1-t)*q)/t
        p,q = t*p+(1-t)*a,t*q+(1-t)*b
        right.append((a,b))
        left.append((p,q))
    assert len(right)==H
    start = (1-b)/a
    rp = [a*start+b for a,b in right]
    lp = [p*start+q for p,q in left]
    assert rp[-1]==1 and lp[0]==0
    for i,t in enumerate(transmission):
        assert rp[i]==t*rp[i+1]+(1-t)*lp[i]
        assert lp[i+1]==(1-t)*rp[i+1]+t*lp[i]
    return rp,lp


def station(H,L,S,t):
    T = L+S-1
    rp,lp = exits(H,[t]*(H-1))
    f = rp[0]
    origin = [1-x for x in lp]
    for k in {0,H//2,H-1}:
        stay = exits(H-k,[t]*(H-1-k))[0][0]
        assert origin[k]*stay==f
    assert sum(origin)/H==(1+f)/2
    return dict(stations=H+1,steps_per_interval=L,station_frames=S,
                transmit=str(t),visible_changes=show(F(L,T)),
                past_only=show(sum(origin)/H),last_interval_past=show(origin[-1]),
                certified_per_change=show(f),certified_per_inspection=show(f*L/T),
                passages_per_tick=show(f/(2*H*T)),
                last_half_and_certified=show(f*L/T/2))


def finite_movies(H,L,S,t,width):
    """Enumerate all visible *words*, two possible letters per row.
    A block starts on arrival, lasts S+L-1 ticks and ends before next arrival.
    """
    T = S+L-1
    def evolve(word,i,j,r,hist,prob):
        movie = hist+(word,)
        laws[len(movie)-1][movie] += prob
        if len(movie)==width:
            return
        if r<S-1:
            evolve(word,i,j,r+1,movie,prob)
            return
        choices = (word+"0",word+"1") if i<j else (word[:-1],)
        for later in choices:
            weight = prob/len(choices)
            if r<T-1:
                evolve(later,i,j,r+1,movie,weight)
                continue
            if j in (0,H):
                evolve(later,j,i,0,movie,weight)
            else:
                evolve(later,j,2*j-i,0,movie,weight*t)
                evolve(later,j,i,0,movie,weight*(1-t))
    laws = [Counter() for _ in range(width)]
    for k,r in product(range(H),range(T)):
        for i,j in ((k,k+1),(k+1,k)):
            n = i*L+(j-i)*max(0,r-S+1)
            for word in product("01",repeat=n):
                evolve("".join(word),i,j,r,(),F(1,2*H*T*2**n))
    for law in laws:
        assert sum(law.values())==1
        assert all(law[h[::-1]]==p for h,p in law.items())
    return laws


def movies():
    out = []
    for H,L,S in ((3,2,1),(3,2,3),(2,1,4)):
        t,u = F(7,8),F(1,3)
        a,b = (finite_movies(H,L,S,p,S+1+L) for p in (t,u))
        tv = [sum(abs(x[m]-y[m]) for m in set(x)|set(y))/2 for x,y in zip(a,b)]
        assert tv[:S+1]==[0]*(S+1)
        one_bit = None
        endpoint = []
        for q in range(1,L+1):
            x,y = a[S+q],b[S+q]
            assert tv[S+q]==F(q*(H-1),H*(L+S-1))*abs(t-u)
            for target in ("endpoints","bit"):
                if target=="bit" and q!=1:
                    continue
                delta = Counter()
                for movie in set(x)|set(y):
                    first,last = len(movie[0]),len(movie[-1])
                    key = (first,last) if target=="endpoints" else ((first//2)^(last//2))%2
                    delta[key] += x[movie]-y[movie]
                gap = sum(map(abs,delta.values()))/2
                assert gap==tv[S+q]
                if target=="bit":
                    one_bit = str(gap)
                else:
                    endpoint.append(str(gap))
        out.append(dict(intervals=H,length=L,hold=S,variation=list(map(str,tv)),
                        endpoint_variation=endpoint,first_bit_variation=one_bit,
                        common_films=len(a[S])))
    return out


def weights():
    # Relative entropy of the closest traffic law to equal weight per
    # word with probability >= f of a retained step given a change.
    n,B = 100,256
    z = sum(B**i for i in range(n))
    q = [F(B**i,z) for i in range(n)]
    rows = []
    for f in (F(1,100),F(1,2),F(99,100),F(1)):
        low = f/n
        i = 0
        while i<n:
            scale = (1-i*low)/sum(q[i:])
            if q[i]*scale>=low:
                break
            i += 1
        p = [low]*i+[scale*x for x in q[i:]]
        assert sum(p)==1 and min(p)>=low
        cost = sum(dec(a)*dec(a/b).ln() for a,b in zip(p,q))/D(2).ln()
        rows.append(dict(target=str(f),bits=show(cost),pinned=sum(x==low for x in p)))
    return dict(rows=n,branching=B,equal_word_ceiling=show(n*min(q)),costs=rows)


def short_chain():
    # Same traffic at every level, ordinary symmetric moves with reflection.
    # An arbitrary number of reversals can precede each surviving addition.
    out = []
    for n in (2,4,8,16,32):
        count = [F(0)]*(n+1)
        count[n]=F(1)
        # Every level is harmonic between the terminals. Solve by elimination.
        diag,back = [F(2)]*(n-1),[F(i==n-2) for i in range(n-1)]
        for i in range(1,n-1):
            back[i]+=back[i-1]/diag[i-1]
            diag[i]-=1/diag[i-1]
        for i in reversed(range(n-1)):
            count[i+1]=(back[i]+(count[i+2] if i<n-2 else 0))/diag[i]
        assert all(count[i]==F(i,n) for i in range(n+1))
        out.append([n,str(count[1]),str(F(1,2**(n-1)))])
    return out


def main():
    h,l,s = 1000,10000,100
    t,u = F(999999,10**6),F(1,2)
    first = F(h-1,h*(l+s-1))*abs(t-u)
    return dict(contact=writing(),matched_movies=movies(),even=short_chain(),
                comparison=[station(h,l,s,x) for x in (t,F(999,1000),u)],
                first_distinct_frames=s+2,variation=show(first),
                selected_variation=show(abs(t-u)),
                long_delay=l+s-1,long_success=show((1+l*first)/2),
                max_independent_error=show(1-(D(".99").ln()/(3*h*l)).exp()),
                weighting=weights())


if __name__=="__main__":
    with localcontext() as ctx:
        ctx.prec=70
        print(json.dumps(main(),indent=2))
