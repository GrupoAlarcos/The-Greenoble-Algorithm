from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 20
outputQubits = 20
shots = 1024


expected = [(1, 0.25),(16, 0.25),(23, 0.25),(29, 0.25),]
	
circuits = [QuantumCircuit(qubits, qubits),]
ALGORITHM = "Grenoble parallel"
	  
ONE = [0, 1]
ZERO = [1, 0]

ORIGINAL_QUBITS = 5
SPLIT = False
def getcirc0_4LLLL() :
	U = QuantumCircuit(1, name="circ0_4LLLL")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc0_0_0() :
	U = QuantumCircuit(1, name="circ0_0_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc0_3LLL() :
	U = QuantumCircuit(2, name="circ0_3LLL")
	U.append(getcirc0_0_0(), range(0, 1))
	U.append(getcirc0_4LLLL(), range(1, 2))
	return U.to_gate()

def getcirc0_2LL() :
	U = QuantumCircuit(3, name="circ0_2LL")
	U.append(getcirc0_0_0(), range(0, 1))
	U.append(getcirc0_3LLL(), range(1, 3))
	return U.to_gate()

def getcirc0_1L() :
	U = QuantumCircuit(4, name="circ0_1L")
	U.append(getcirc0_0_0(), range(0, 1))
	U.append(getcirc0_2LL(), range(1, 4))
	return U.to_gate()

def getcirc0_0() :
	U = QuantumCircuit(5, name="circ0_0")
	U.append(getcirc0_0_0(), range(0, 1))
	U.append(getcirc0_1L(), range(1, 5))
	return U.to_gate()

def getcirc1_2RL_0() :
	U = QuantumCircuit(1, name="circ1_2RL_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc1_0_0() :
	U = QuantumCircuit(1, name="circ1_0_0")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc1_3RLL() :
	U = QuantumCircuit(2, name="circ1_3RLL")
	U.append(getcirc1_2RL_0(), range(0, 1))
	U.append(getcirc1_2RL_0(), range(1, 2))
	return U.to_gate()

def getcirc1_2RL() :
	U = QuantumCircuit(3, name="circ1_2RL")
	U.append(getcirc1_2RL_0(), range(0, 1))
	U.append(getcirc1_3RLL(), range(1, 3))
	return U.to_gate()

def getcirc1_1R() :
	U = QuantumCircuit(4, name="circ1_1R")
	U.append(getcirc1_2RL_0(), range(0, 1))
	U.append(getcirc1_2RL(), range(1, 4))
	return U.to_gate()

def getcirc1_0() :
	U = QuantumCircuit(5, name="circ1_0")
	U.append(getcirc1_0_0(), range(0, 1))
	U.append(getcirc1_1R(), range(1, 5))
	return U.to_gate()

def getcirc2_1R_0() :
	U = QuantumCircuit(1, name="circ2_1R_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc2_0_0() :
	U = QuantumCircuit(1, name="circ2_0_0")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc2_3RLR() :
	U = QuantumCircuit(2, name="circ2_3RLR")
	U.append(getcirc2_0_0(), range(0, 1))
	U.append(getcirc2_0_0(), range(1, 2))
	return U.to_gate()

def getcirc2_2RL() :
	U = QuantumCircuit(3, name="circ2_2RL")
	U.append(getcirc2_0_0(), range(0, 1))
	U.append(getcirc2_3RLR(), range(1, 3))
	return U.to_gate()

def getcirc2_1R() :
	U = QuantumCircuit(4, name="circ2_1R")
	U.append(getcirc2_1R_0(), range(0, 1))
	U.append(getcirc2_2RL(), range(1, 4))
	return U.to_gate()

def getcirc2_0() :
	U = QuantumCircuit(5, name="circ2_0")
	U.append(getcirc2_0_0(), range(0, 1))
	U.append(getcirc2_1R(), range(1, 5))
	return U.to_gate()

def getcirc3_3RRR_0() :
	U = QuantumCircuit(1, name="circ3_3RRR_0")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def getcirc3_4RRRL() :
	U = QuantumCircuit(1, name="circ3_4RRRL")
	U.ry(1.5707963705062866, 0)
	return U.to_gate()

def getcirc3_3RRR() :
	U = QuantumCircuit(2, name="circ3_3RRR")
	U.append(getcirc3_3RRR_0(), range(0, 1))
	U.append(getcirc3_4RRRL(), range(1, 2))
	return U.to_gate()

def getcirc3_2RR() :
	U = QuantumCircuit(3, name="circ3_2RR")
	U.append(getcirc3_4RRRL(), range(0, 1))
	U.append(getcirc3_3RRR(), range(1, 3))
	return U.to_gate()

def getcirc3_1R() :
	U = QuantumCircuit(4, name="circ3_1R")
	U.append(getcirc3_4RRRL(), range(0, 1))
	U.append(getcirc3_2RR(), range(1, 4))
	return U.to_gate()

def getcirc3_0() :
	U = QuantumCircuit(5, name="circ3_0")
	U.append(getcirc3_4RRRL(), range(0, 1))
	U.append(getcirc3_1R(), range(1, 5))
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
circuits[0].append(getcirc0_0(), [0,1,2,3,4])
circuits[0].append(getcirc1_0(), [5,6,7,8,9])
circuits[0].append(getcirc2_0(), [10,11,12,13,14])
circuits[0].append(getcirc3_0(), [15,16,17,18,19])


for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)

#expanded = circuits[0].decompose(reps=2)   # Esto es para pintar el circuit. A mayor reps, más detalla.
#print(expanded)