from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 40
outputQubits = 40
shots = 1024


expected = [(1, 0.25),(516, 0.25),(624, 0.25),(1021, 0.25),]
	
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

def getcirc1_1R_0() :
	U = QuantumCircuit(1, name="circ1_1R_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc1_0_0() :
	U = QuantumCircuit(1, name="circ1_0_0")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc1_8RLLLLLLR() :
	U = QuantumCircuit(2, name="circ1_8RLLLLLLR")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_1R_0(), range(1, 2))
	return U.to_gate()

def getcirc1_7RLLLLLL() :
	U = QuantumCircuit(3, name="circ1_7RLLLLLL")
	U.append(getcirc1_0_0(), range(0, 1))
	U.append(getcirc1_8RLLLLLLR(), range(1, 3))
	return U.to_gate()

def getcirc1_6RLLLLL() :
	U = QuantumCircuit(4, name="circ1_6RLLLLL")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_7RLLLLLL(), range(1, 4))
	return U.to_gate()

def getcirc1_5RLLLL() :
	U = QuantumCircuit(5, name="circ1_5RLLLL")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_6RLLLLL(), range(1, 5))
	return U.to_gate()

def getcirc1_4RLLL() :
	U = QuantumCircuit(6, name="circ1_4RLLL")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_5RLLLL(), range(1, 6))
	return U.to_gate()

def getcirc1_3RLL() :
	U = QuantumCircuit(7, name="circ1_3RLL")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_4RLLL(), range(1, 7))
	return U.to_gate()

def getcirc1_2RL() :
	U = QuantumCircuit(8, name="circ1_2RL")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_3RLL(), range(1, 8))
	return U.to_gate()

def getcirc1_1R() :
	U = QuantumCircuit(9, name="circ1_1R")
	U.append(getcirc1_1R_0(), range(0, 1))
	U.append(getcirc1_2RL(), range(1, 9))
	return U.to_gate()

def getcirc1_0() :
	U = QuantumCircuit(10, name="circ1_0")
	U.append(getcirc1_0_0(), range(0, 1))
	U.append(getcirc1_1R(), range(1, 10))
	return U.to_gate()

def getcirc2_8RLLRRRLL_0() :
	U = QuantumCircuit(1, name="circ2_8RLLRRRLL_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc2_3RLL_0() :
	U = QuantumCircuit(1, name="circ2_3RLL_0")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc2_8RLLRRRLL() :
	U = QuantumCircuit(2, name="circ2_8RLLRRRLL")
	U.append(getcirc2_8RLLRRRLL_0(), range(0, 1))
	U.append(getcirc2_8RLLRRRLL_0(), range(1, 2))
	return U.to_gate()

def getcirc2_7RLLRRRL() :
	U = QuantumCircuit(3, name="circ2_7RLLRRRL")
	U.append(getcirc2_8RLLRRRLL_0(), range(0, 1))
	U.append(getcirc2_8RLLRRRLL(), range(1, 3))
	return U.to_gate()

def getcirc2_6RLLRRR() :
	U = QuantumCircuit(4, name="circ2_6RLLRRR")
	U.append(getcirc2_8RLLRRRLL_0(), range(0, 1))
	U.append(getcirc2_7RLLRRRL(), range(1, 4))
	return U.to_gate()

def getcirc2_5RLLRR() :
	U = QuantumCircuit(5, name="circ2_5RLLRR")
	U.append(getcirc2_3RLL_0(), range(0, 1))
	U.append(getcirc2_6RLLRRR(), range(1, 5))
	return U.to_gate()

def getcirc2_4RLLR() :
	U = QuantumCircuit(6, name="circ2_4RLLR")
	U.append(getcirc2_3RLL_0(), range(0, 1))
	U.append(getcirc2_5RLLRR(), range(1, 6))
	return U.to_gate()

def getcirc2_3RLL() :
	U = QuantumCircuit(7, name="circ2_3RLL")
	U.append(getcirc2_3RLL_0(), range(0, 1))
	U.append(getcirc2_4RLLR(), range(1, 7))
	return U.to_gate()

def getcirc2_2RL() :
	U = QuantumCircuit(8, name="circ2_2RL")
	U.append(getcirc2_8RLLRRRLL_0(), range(0, 1))
	U.append(getcirc2_3RLL(), range(1, 8))
	return U.to_gate()

def getcirc2_1R() :
	U = QuantumCircuit(9, name="circ2_1R")
	U.append(getcirc2_8RLLRRRLL_0(), range(0, 1))
	U.append(getcirc2_2RL(), range(1, 9))
	return U.to_gate()

def getcirc2_0() :
	U = QuantumCircuit(10, name="circ2_0")
	U.append(getcirc2_3RLL_0(), range(0, 1))
	U.append(getcirc2_1R(), range(1, 10))
	return U.to_gate()

def getcirc3_8RRRRRRRR_0() :
	U = QuantumCircuit(1, name="circ3_8RRRRRRRR_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc3_0_0() :
	U = QuantumCircuit(1, name="circ3_0_0")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc3_8RRRRRRRR() :
	U = QuantumCircuit(2, name="circ3_8RRRRRRRR")
	U.append(getcirc3_8RRRRRRRR_0(), range(0, 1))
	U.append(getcirc3_0_0(), range(1, 2))
	return U.to_gate()

def getcirc3_7RRRRRRR() :
	U = QuantumCircuit(3, name="circ3_7RRRRRRR")
	U.append(getcirc3_0_0(), range(0, 1))
	U.append(getcirc3_8RRRRRRRR(), range(1, 3))
	return U.to_gate()

def getcirc3_6RRRRRR() :
	U = QuantumCircuit(4, name="circ3_6RRRRRR")
	U.append(getcirc3_0_0(), range(0, 1))
	U.append(getcirc3_7RRRRRRR(), range(1, 4))
	return U.to_gate()

def getcirc3_5RRRRR() :
	U = QuantumCircuit(5, name="circ3_5RRRRR")
	U.append(getcirc3_0_0(), range(0, 1))
	U.append(getcirc3_6RRRRRR(), range(1, 5))
	return U.to_gate()

def getcirc3_4RRRR() :
	U = QuantumCircuit(6, name="circ3_4RRRR")
	U.append(getcirc3_0_0(), range(0, 1))
	U.append(getcirc3_5RRRRR(), range(1, 6))
	return U.to_gate()

def getcirc3_3RRR() :
	U = QuantumCircuit(7, name="circ3_3RRR")
	U.append(getcirc3_0_0(), range(0, 1))
	U.append(getcirc3_4RRRR(), range(1, 7))
	return U.to_gate()

def getcirc3_2RR() :
	U = QuantumCircuit(8, name="circ3_2RR")
	U.append(getcirc3_0_0(), range(0, 1))
	U.append(getcirc3_3RRR(), range(1, 8))
	return U.to_gate()

def getcirc3_1R() :
	U = QuantumCircuit(9, name="circ3_1R")
	U.append(getcirc3_0_0(), range(0, 1))
	U.append(getcirc3_2RR(), range(1, 9))
	return U.to_gate()

def getcirc3_0() :
	U = QuantumCircuit(10, name="circ3_0")
	U.append(getcirc3_0_0(), range(0, 1))
	U.append(getcirc3_1R(), range(1, 10))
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
circuits[0].append(getcirc2_0(), [20,21,22,23,24,25,26,27,28,29])
circuits[0].append(getcirc3_0(), [30,31,32,33,34,35,36,37,38,39])


for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)

#expanded = circuits[0].decompose(reps=2)   # Esto es para pintar el circuit. A mayor reps, más detalla.
#print(expanded)