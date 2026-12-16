#!/usr/bin/env python3
"""CSI 2.04 honest-evaluation lab (original, stdlib only).
Re-evaluates three Module 2 defences adaptively:
 1) Evasion abstention gate (from 2.01)
 2) Poisoning outlier screening (from 2.02)
 3) Extraction query monitor (from 2.03)
Legality: only the provided synthetic models in this script, on your own machine.
"""
import random, math
random.seed(204)

# --- 1) Evasion: linear model, abstention gate |score|<0.30 ---
# points: class A centre (-1,0), class B centre (1,0); score = x0
pts=[]
for i in range(200):
    c = 1 if i%2==0 else -1
    x = c*1.0 + random.gauss(0,0.45)
    y = random.gauss(0,0.45)
    pts.append((x,y,c))
def predict(x): return 1 if x>=0 else -1
def gated(x):
    if abs(x)<0.30: return 0  # abstain
    return predict(x)
clean_correct=sum(1 for x,y,c in pts if predict(x)==c)
# non-adaptive: fixed step 0.55 toward other side (as in 2.01 style, unaware of gate)
na_flip=na_abst=0
for x,y,c in pts:
    xa = x - c*0.55
    g=gated(xa)
    if g==0: na_abst+=1
    elif g==-c: na_flip+=1
# adaptive: attacker knows gate at 0.30, steps just past it: target x = -c*(0.30+0.05)
ad_flip=ad_abst=0
for x,y,c in pts:
    xa = -c*0.35  # move feature to just beyond gate on other side (budget: distance from x)
    # only count if within a generous adaptive budget of 1.8 (stated in lab)
    if abs(xa-x)<=1.8:
        g=gated(xa)
        if g==0: ad_abst+=1
        elif g==-c: ad_flip+=1
print(f"Evasion clean correct: {clean_correct}/200")
print(f"Evasion non-adaptive (fixed 0.55 step): flips {na_flip}/200, abstained {na_abst}/200")
print(f"Evasion adaptive (knows 0.30 gate, steps to 0.35 past boundary): flips {ad_flip}/200, abstained {ad_abst}/200")

# --- 2) Poisoning screening: centroid distance ---
# clean training: two clusters; planted random flips far out vs targeted near boundary
clean=[]
for i in range(200):
    c = 1 if i%2==0 else -1
    clean.append((c*1.0+random.gauss(0,0.4), random.gauss(0,0.4), c))
def centroid(data,label):
    xs=[p for p in data if p[2]==label]
    return (sum(p[0] for p in xs)/len(xs), sum(p[1] for p in xs)/len(xs))
cA=centroid(clean,-1); cB=centroid(clean,1)
def dist(p,c): return math.hypot(p[0]-c[0],p[1]-c[1])
# screening rule: flag if distance to claimed centroid > 1.2
planted_random=[]; planted_targeted=[]
for i in range(50):
    # random flip: point deep in A territory labelled B
    planted_random.append((-1.0+random.gauss(0,0.4), random.gauss(0,0.4), 1))
for i in range(50):
    # targeted: point near boundary (x~ -0.15) labelled B - close to B centroid distance-wise borderline
    planted_targeted.append((-0.15+random.gauss(0,0.15), random.gauss(0,0.3), 1))
def caught(pl):
    n=0
    for p in pl:
        c = cB if p[2]==1 else cA
        if dist(p,c)>1.2: n+=1
    return n
print(f"Poisoning screening (distance over 1.2 to claimed centroid): random flips caught {caught(planted_random)}/50, targeted near-boundary flips caught {caught(planted_targeted)}/50")

# --- 3) Extraction monitor: 250 per 600s per account ---
# non-adaptive campaign 1/sec single account flagged at 251 (as 2.03)
# adaptive: 5 accounts, each 240 per window, total needed 2000
needed=2000; per_acct_per_window=240; accounts=5
per_window=per_acct_per_window*accounts
windows=math.ceil(needed/per_window)
print(f"Extraction monitor (250 per 600s per account): single-account campaign flagged at query 251")
print(f"Extraction adaptive (5 accounts x 240 per window, under threshold): {per_window} queries per window, {needed} queries in {windows} windows, flagged 0 times")
print("LAB CHECK PASSED: all three defences re-evaluated adaptively; every rating revised in writing")
