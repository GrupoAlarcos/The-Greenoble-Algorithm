from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 20
outputQubits = 20
shots = 1024


expected = [(1, 0.5),(1021, 0.5),]
	
circuits = [QuantumCircuit(qubits, qubits),]
ALGORITHM = "Grenoble parallel"
	  
ONE = [0, 1]
ZERO = [1, 0]

ORIGINAL_QUBITS = 10
SPLIT = False
def getcirc0_9LLLLLLLLL() :
	U = QuantumCircuit(1, name="circ0_9LLLLLLLLL")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc0_6LLLLLL_0() :
	U = QuantumCircuit(1, name="circ0_6LLLLLL_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc0_8LLLLLLLL() :
	U = QuantumCircuit(2, name="circ0_8LLLLLLLL")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_9LLLLLLLLL(), range(1, 2))
	return U.to_gate()

def getcirc0_7LLLLLLL() :
	U = QuantumCircuit(3, name="circ0_7LLLLLLL")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_8LLLLLLLL(), range(1, 3))
	return U.to_gate()

def getcirc0_6LLLLLL() :
	U = QuantumCircuit(4, name="circ0_6LLLLLL")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_7LLLLLLL(), range(1, 4))
	return U.to_gate()

def getcirc0_5LLLLL() :
	U = QuantumCircuit(5, name="circ0_5LLLLL")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_6LLLLLL(), range(1, 5))
	return U.to_gate()

def getcirc0_4LLLL() :
	U = QuantumCircuit(6, name="circ0_4LLLL")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_5LLLLL(), range(1, 6))
	return U.to_gate()

def getcirc0_3LLL() :
	U = QuantumCircuit(7, name="circ0_3LLL")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_4LLLL(), range(1, 7))
	return U.to_gate()

def getcirc0_2LL() :
	U = QuantumCircuit(8, name="circ0_2LL")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_3LLL(), range(1, 8))
	return U.to_gate()

def getcirc0_1L() :
	U = QuantumCircuit(9, name="circ0_1L")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_2LL(), range(1, 9))
	return U.to_gate()

def getcirc0_0() :
	U = QuantumCircuit(10, name="circ0_0")
	U.append(getcirc0_6LLLLLL_0(), range(0, 1))
	U.append(getcirc0_1L(), range(1, 10))
	return U.to_gate()

def getcirc1_8RRRRRRRR_0() :
	U = QuantumCircuit(1, name="circ1_8RRRRRRRR_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc1_1R_0() :
	U = QuantumCircuit(1, name="circ1_1R_0")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc1_8RRRRRRRR() :
	U = QuantumCircuit(2, name="circ1_8RRRRRRRR")
	U.append(getcirc1_8RRRRRRRR_0(), range(0, 1))
	U.append(getcirc1_1R_0(), range(1, 2))
	return U.to_gate()

def getcirc1_7RRRRRRR() :
	U = QuantumCircuit(3, name="circ1_7RRRRRRR")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_8RRRRRRRR(), range(1, 3))
	return U.to_gate()

def getcirc1_6RRRRRR() :
	U = QuantumCircuit(4, name="circ1_6RRRRRR")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_7RRRRRRR(), range(1, 4))
	return U.to_gate()

def getcirc1_5RRRRR() :
	U = QuantumCircuit(5, name="circ1_5RRRRR")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_6RRRRRR(), range(1, 5))
	return U.to_gate()

def getcirc1_4RRRR() :
	U = QuantumCircuit(6, name="circ1_4RRRR")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_5RRRRR(), range(1, 6))
	return U.to_gate()

def getcirc1_3RRR() :
	U = QuantumCircuit(7, name="circ1_3RRR")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_4RRRR(), range(1, 7))
	return U.to_gate()

def getcirc1_2RR() :
	U = QuantumCircuit(8, name="circ1_2RR")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_3RRR(), range(1, 8))
	return U.to_gate()

def getcirc1_1R() :
	U = QuantumCircuit(9, name="circ1_1R")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_2RR(), range(1, 9))
	return U.to_gate()

def getcirc1_0() :
	U = QuantumCircuit(10, name="circ1_0")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_1R(), range(1, 10))
	return U.to_gate()





startQubit = qubits-outputQubits

########### OJO: dependiendo del problema, es posible que necesites que los cúbits se pongan en superposición al principio.
########### Si lo necesitas y el algoritmo no lo ha hecho, descomenta las líneas siguientes. ¡Feliz ejecución 🤪!

'''
for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].h(j)
'''

for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].h(j)
circuits[0].append(getcirc0_0(), [0,1,2,3,4,5,6,7,8,9])
circuits[0].append(getcirc1_0(), [10,11,12,13,14,15,16,17,18,19])


for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)

expanded = circuits[0].decompose(reps=10)   # Esto es para pintar el circuit. A mayor reps, más detalla.
print(expanded)
print(expanded.depth())