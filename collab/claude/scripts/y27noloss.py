# Value of Y25: strict coverage with the DM3 loss term (omega'-1/2)_+ removed (hypothetical).
import sys
sys.path.insert(0,'.')
import y22, y26strict as S
y22.LOSS=False
t,eta=map(float,sys.argv[1].split(','))
S.run(t,eta,[float(x) for x in sys.argv[2].split(',')]); print(S.STAT)
