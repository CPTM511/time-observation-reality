"""Self-contained rational interval certificate. Python 3 standard library only.
Eight-site example, common reference, signs on sites 2 and 5 (zero indexed).
No eigensolver, no floating-point estimate, no library value of pi or log.
"""
from fractions import Fraction as Q

grid=10**60


def require(flag):
    if not flag:raise ArithmeticError('certificate failed')


def lower(x):return Q((x*grid)//1,grid)
def upper(x):return -lower(-x)


class B:
    def __init__(self,x,y=None):
        if isinstance(x,B):
            self.lo,self.hi=x.lo,x.hi
            return
        if y is None:y=x
        require(x<=y)
        self.lo,self.hi=lower(Q(x)),upper(Q(y))
    def __add__(self,x):
        x=B(x)
        return B(self.lo+x.lo,self.hi+x.hi)
    __radd__=__add__
    def __neg__(self):
        return B(-self.hi,-self.lo)
    def __sub__(self,x):
        return self+(-B(x))
    def __rsub__(self,x):
        return B(x)+(-self)
    def __mul__(self,x):
        x=B(x)
        a=[u*v for u in (self.lo,self.hi)for v in (x.lo,x.hi)]
        return B(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=B(x)
        require(x.lo*x.hi>0)
        return self*B(1/x.hi,1/x.lo)
    def __rtruediv__(self,x):
        return B(x)/self


def atan_reciprocal(k,n=58):
    # even n, first omitted term positive
    require(n%2==0 and k>1)
    a=sum(Q((-1)**j,(2*j+1)*k**(2*j+1))for j in range(n))
    return B(a,a+Q(1,(2*n+1)*k**(2*n+1)))


def log_small(x,n=70):
    w=(x-1)/(x+1)
    r=max(abs(w.lo),abs(w.hi))
    require(r<Q(34,100))
    a=B(0)
    for j in range(n-1,-1,-1):
        a=Q(1,2*j+1)+w*w*a
    # bound the omitted series by a geometric majorant
    b=2*r**(2*n+1)/((2*n+1)*(1-r*r))
    return 2*w*a+B(-b,b)


def log_box(x):
    require(x.lo>0)
    k=0
    while x.lo<1:x=2*x;k-=1
    while x.lo>=2:x=x/2;k+=1
    return log_small(x)+k*log_small(B(2))


def char(x):
    # determinant of xI-T
    f,g=1,x
    for i in range(1,8):
        f,g=g,x*g-(i*(8-i))**2*f
    return g


def bracket(i):
    a,b=Q(i),Q(i+1)
    require(char(a)*char(b)<0)
    for _ in range(182):
        m=(a+b)/2
        if char(a)*char(m)<0:b=m
        else:a=m
    require(char(a)*char(b)<0)
    return B(a,b)


def test():
    pi=16*atan_reciprocal(5)-4*atan_reciprocal(239)
    c=[B(Q(1,2)),1/pi,0,-1/(3*pi),0,1/(5*pi),0,-1/(7*pi)]
    h=B(0)
    for i in (2,8,17,26):
        root=bracket(i)
        v=[B(1)]
        for j in range(7):
            v.append((root*v[-1]-(j*(8-j)*v[-2] if j else 0))/((j+1)*(7-j)))
        p=sum(a*b for a,b in zip(c,v))
        require(0<p.lo and p.hi<1)
        # opposite T eigenvalue contributes equally at an odd site separation
        h+=2*log_box((1-p)/p)*v[2]*v[5]/sum(a*a for a in v)
    contrast=-4*h*c[3]
    for name,interval,m in [('h[2,5]',h,-119925001387),('Dopp-Dsame',contrast,-50897751390)]:
        require(Q(m,10**12)<interval.lo and interval.hi<Q(m+1,10**12))
        print(name,'in',f'({m}, {m+1}) / 10^12')


if __name__=='__main__':test()
