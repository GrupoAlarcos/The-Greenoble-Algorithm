from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 10
outputQubits = 10
shots = 1024


expected = [(1, 0.5),(1021, 0.5),]
	
circuits = [QuantumCircuit(qubits, qubits)]
ALGORITHM = "Grenoble"
	  
ONE = [0, 1]
ZERO = [1, 0]

ORIGINAL_QUBITS = 10
SPLIT = False
def get0():
	U = QuantumCircuit(10, name="0")
	U.x(0)
	U.append(get1L().control(1), [0,1,2,3,4,5,6,7,8,9])
	U.x(0)
	U.append(get1R().control(1), [0,1,2,3,4,5,6,7,8,9])
	return U.to_gate()

def get1R():
	U = QuantumCircuit(9, name="1R")
	U.ry(1.5707963705062866, 0)
	U.append(get2RR(), [1,2,3,4,5,6,7,8])
	return U.to_gate()

def get1L():
	U = QuantumCircuit(9, name="1L")
	U.ry(-1.5707963705062866, 0)
	U.append(get2LL(), [1,2,3,4,5,6,7,8])
	return U.to_gate()

def get8RRRRRRRR():
	U = QuantumCircuit(2, name="8RRRRRRRR")
	U.ry(-1.5707963705062866, 0)
	U.ry(1.5707963705062866, 1)
	return U.to_gate()

def get7RRRRRRR():
	U = QuantumCircuit(3, name="7RRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get8RRRRRRRR(), [1,2])
	return U.to_gate()

def get7LLLLLLL():
	U = QuantumCircuit(3, name="7LLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get8RRRRRRRR(), [1,2])
	return U.to_gate()

def get6RRRRRR():
	U = QuantumCircuit(4, name="6RRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get7RRRRRRR(), [1,2,3])
	return U.to_gate()

def get6LLLLLL():
	U = QuantumCircuit(4, name="6LLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get7LLLLLLL(), [1,2,3])
	return U.to_gate()

def get5RRRRR():
	U = QuantumCircuit(5, name="5RRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get6RRRRRR(), [1,2,3,4])
	return U.to_gate()

def get5LLLLL():
	U = QuantumCircuit(5, name="5LLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get6LLLLLL(), [1,2,3,4])
	return U.to_gate()

def get4LLLL():
	U = QuantumCircuit(6, name="4LLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get5LLLLL(), [1,2,3,4,5])
	return U.to_gate()

def get4RRRR():
	U = QuantumCircuit(6, name="4RRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get5RRRRR(), [1,2,3,4,5])
	return U.to_gate()

def get3LLL():
	U = QuantumCircuit(7, name="3LLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get4LLLL(), [1,2,3,4,5,6])
	return U.to_gate()

def get3RRR():
	U = QuantumCircuit(7, name="3RRR")
	U.ry(1.5707963705062866, 0)
	U.append(get4RRRR(), [1,2,3,4,5,6])
	return U.to_gate()

def get2RR():
	U = QuantumCircuit(8, name="2RR")
	U.ry(1.5707963705062866, 0)
	U.append(get3RRR(), [1,2,3,4,5,6,7])
	return U.to_gate()

def get2LL():
	U = QuantumCircuit(8, name="2LL")
	U.ry(-1.5707963705062866, 0)
	U.append(get3LLL(), [1,2,3,4,5,6,7])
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
circuits[0].append(get0(), [0,1,2,3,4,5,6,7,8,9])

for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)

#expanded = circuits[0].decompose(reps=2)   # Esto es para pintar el circuit. A mayor reps, más detalla.
#print(expanded)