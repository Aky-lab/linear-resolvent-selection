"""Strict monotonicity example for the compression in Theorem 4.2."""
import numpy as np
# Showing why one cannot reverse the comparison.
R=np.diag([.8,.5,.3])
for D in [[0,1],[1]]:
    print('cut', D, 'b',1/np.linalg.norm(R[np.ix_(D,D)],ord=2)-1)

assert np.isclose(1/R[0,0]-1,.25) and np.isclose(1/R[1,1]-1,1)
assert np.isclose(np.linalg.norm(R[:2,:2],ord=2),.8)

# Test the constrained minimum in (schur) with a non-invariant subspace.
A = np.array([[1.,-1.,0.],[-1.,3.,-2.],[0.,-2.,2.]])
J = np.array([[2**-.5,0.],[2**-.5,0.],[0.,1.]])
a = np.array([.6,.8])
kernel = np.array([1.,-1.,0.])
h = .4
for discount in [0.,1e-8,.15]:
    s = max(discount, np.exp(-1/h**2))
    H = np.eye(3)+A/s
    RJ = np.linalg.solve(H,J)
    M = J.T@RJ
    dual = np.linalg.solve(M,a)
    w = RJ@dual
    np.testing.assert_allclose(J.T@w,a)
    np.testing.assert_allclose(w@H@w,a@dual)
    assert abs(kernel@H@w)<1e-10
    for t in [-.5,.5]:
        z = w+t*kernel
        assert z@H@z > w@H@w
print("Constrained minimum and discount floor passed")
