from fractions import Fraction as F
from itertools import combinations, product
from math import prod

# Each error table marks left, right, or both. Check all four-corner orientations too.
def table_marks():
    for flags in product([(1,0),(0,1),(1,1)], repeat=4):
        yield tuple(x for pair in flags for x in pair)

def mark_test():
    outcomes=0
    for pair in [None]+list(combinations(range(8),2)):
        labels=list(range(8))
        if pair is not None:
            labels[pair[1]]=labels[pair[0]]
        multiplicities={x:labels.count(x) for x in labels}
        for marks in table_marks():
            assert sum(marks)>=4
            assert any(mark and multiplicities[p]==1 for p,mark in zip(labels,marks))
            outcomes+=1
    return outcomes

def expectation(labels,marks,color_slots,k=7):
    ret=F(1)
    for p in set(labels):
        active=[color_slots[i] for i in range(8) if labels[i]==p and marks[i]]
        ret*=sum((prod(F(int(color==i))-F(1,k) for i in active)
                  for color in range(k)),F(0))/k
    return ret

if __name__=='__main__':
    count=mark_test()
    pc=0
    for pair in [None]+list(combinations(range(8),2)):
        labels=list(range(8))
        if pair is not None: labels[pair[1]]=labels[pair[0]]
        for ms in table_marks():
            assert expectation(labels,ms,(0,1,2,3,4,5,6,0))==0
            pc+=1
    # A 6-or-fewer case can survive and is intentionally not discarded.
    assert expectation([0,1,0,2,3,4,3,5],(1,0,1,0,1,0,1,0),(0,1,0,2,3,4,3,5))>0
    print(count,'mark configurations;',pc,'exact factorized color expectations')

