# Elliptic Curve over prime field (simplified, educational)
from math import gcd
 
def mod_inv(a, p): return pow(a, p-2, p)
 
def ec_add(P, Q, a, p):
    if P is None: return Q
    if Q is None: return P
    x1,y1=P; x2,y2=Q
    if x1==x2:
        if y1!=y2: return None  # Point at infinity
        lam=(3*x1*x1+a)*mod_inv(2*y1,p)%p
       else: lam=(y2-y1)*mod_inv(x2-x1,p)%p
    x3=(lam*lam-x1-x2)%p
    y3=(lam*(x1-x3)-y1)%p
    return x3,y3
 
def ec_mul(k, P, a, p):
    R=None; Q=P
    while k>0:
        if k&1: R=ec_add(R,Q,a,p)
        Q=ec_add(Q,Q,a,p); k>>=1
    return R
 
# secp256k1-like (tiny params for demo)
p=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
a=0; b=7
Gx=0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
Gy=0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
G=(Gx%p,Gy%p)
# Use small demo values
p2=23; a2=1; b2=1; G2=(0,1)
k_alice=7; k_bob=11
A=ec_mul(k_alice,G2,a2,p2); B=ec_mul(k_bob,G2,a2,p2)
S_alice=ec_mul(k_alice,B,a2,p2); S_bob=ec_mul(k_bob,A,a2,p2)
print(f"Alice public key: {A}")
print(f"Bob   public key: {B}")
print(f"Shared secret (Alice): {S_alice}")
print(f"Shared secret (Bob):   {S_bob}")
print(f"Keys match: {S_alice==S_bob}")
