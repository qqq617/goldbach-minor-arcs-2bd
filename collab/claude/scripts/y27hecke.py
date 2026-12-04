# Y25 via Hecke separation (discrete spectrum only; continuous spectrum pending): strict coverage.
import sys
sys.path.insert(0,'.')
import y22, y26strict as S
y22.HECKE='opt' if len(sys.argv)>3 and sys.argv[3]=='opt' else True
t,eta=map(float,sys.argv[1].split(','))
S.run(t,eta,[float(x) for x in sys.argv[2].split(',')]); print(S.STAT)
