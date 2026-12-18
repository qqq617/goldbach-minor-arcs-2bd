from fractions import Fraction as F
from itertools import product

fp=lambda *x:tuple(map(F,x))
corners=[]
for S,N,PS,B,b,g,H in product(
   fp(".29989",".300185"),fp(".28995",".29005"),fp(".5624",".5625"),
   fp(".2899",".2903"),fp("0",".0054"),fp("0",".00275"),fp("0",".0085")):
   for G,K,alpha,J1 in product((0,g),(S/2,N+PS+S-1),fp("0"),fp(".130",".149")):
       e=g-G
       P=PS-S
       FF=N-P
       W=N-g
       Q=S-b
       L=S-K
       H1=S-J1
       T=Q+W+L
       C0=Q+W
       C_orig=N+S
       U=b+2*S-B
       X=K+U+alpha-H
       for J0 in (F(".01899"),FF-G):
            raw3=2*U+W+2*J0+2*S+3*H1+L+alpha+2*(J1-L)-H
            assert raw3==2*U+W+2*J0+5*S-J1-L+alpha-H
            ext=2*K+(J1-S)+(Q+T-4*S)
            marked=raw3+ext
            assert marked==2*K+2*U+W+2*J0+2*S+N-2*b-g+alpha-H
            outside=(P-e-W)+(C0+S+K)-2*C_orig-2*(S+K)
            N3=outside+marked/2
            coarse3=S-b-2*g-B+(alpha-H)/2
            assert N3-coarse3==J0-(FF-G)
            signed4=N3+L/2+(2*K-X-J0)/2
            simp=(S-B)/2-3*b/2-2*g+J0/2-(FF-G)
            assert signed4==simp
            assert signed4<= (S-B-(FF-G))/2-3*b/2-2*g
            assert G/2-2*g<=0
            corners.append(signed4)
assert max(corners)==F("-.0086750")
assert (F(".300185")-F(".289900")-F(".027340"))/2==F("-.0085275")
assert max(corners)-F("-.0054")==-F(".0032750")
print("exact corner records",len(corners),"max",max(corners),"margin",F("-.0054")-max(corners))
