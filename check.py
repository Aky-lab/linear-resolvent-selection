"""Strict monotonicity example for the compression in Theorem 4.2."""
import numpy as np
# Showing why one cannot reverse the comparison.
R=np.diag([.8,.5,.3])
for D in [[0,1],[1]]:
    print('cut', D, 'b',1/np.linalg.norm(R[np.ix_(D,D)],ord=2)-1)

assert np.isclose(1/R[0,0]-1,.25) and np.isclose(1/R[1,1]-1,1)
assert np.isclose(np.linalg.norm(R[:2,:2],ord=2),.8)
