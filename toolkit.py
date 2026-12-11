import numpy as np

# The I matrix
I = np.array([[1,0], [0,1]] , dtype=complex)

# The X matrix
X = np.array([[0,1], [1,0]] , dtype=complex)

# The Y matrix
Y = np.array([[0,-1j], [1j,0]], dtype=complex)

# The Z matrix
Z = np.array([[1,0], [0,-1]], dtype=complex)

class Test_pauli:
    def __init__(self):
        super.__init__()
    def Herm(A):
        B = np.transpose(np.conjugate(A))
        return B 
    def square(A):
        B = np.dot(A,A)
        return B

print(I == Test_pauli.square(X))
