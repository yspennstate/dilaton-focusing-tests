from math import tan
from math import exp,log,pi
from itertools import product
for L in (.5,1,2,10):
    def H(z):return 20000*exp(z)+20*log(L-z)
    h=.0002
    actual=(H(h)+H(-h)-2*H(0))/h**2-(H(h)-H(-h))/(2*h)
    target=20*(1/L-1/L**2)
    assert abs(actual-target)<1e-4,(L,actual,target)
    print('L',L,'finite difference',actual,'expected',target)

# Compare the two-sector formula with the rounded entries in the table.
for nus,L,target in [((1,1),1,0),((1,0),1,.640488),((1,2),.6,2.340216)]:
    assert max(nus)*L < pi/2
    a,b=[-10*v/tan(v*L) if v else -10/L for v in nus]
    deficit=(a*a+b*b)/10-(a+b)**2/20
    assert abs(deficit-(a-b)**2/20) < 1e-12
    assert abs(deficit-target) < 5e-7
    print('frequencies',nus,'L',L,'deficit',deficit)

# Equation (1) at b=3, with the common deficit subtracted on both sides.
n=0
for a,p,g,s in product(range(-9,10),repeat=4):
    assert 4*(g-3*s*s-a*(p+s))*3==12*(g-a*p)+a*a-(6*s+a)**2
    n+=1
assert n==19**4
print(n,'square identities')
