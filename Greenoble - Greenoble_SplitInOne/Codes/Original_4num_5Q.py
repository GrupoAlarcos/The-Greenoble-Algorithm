from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 5
outputQubits = 5
shots = 1024


expected = [(1, 0.25),(16, 0.25),(23, 0.25),(29, 0.25),]
	
circuits = [QuantumCircuit(qubits, qubits)]
ALGORITHM = "Grenoble"
	  
ONE = [0, 1]
ZERO = [1, 0]

ORIGINAL_QUBITS = 5
SPLIT = False
def get1L():
	U = QuantumCircuit(4, name="1L")
	U.ry(-1.5707963705062866, 0)
	U.append(get2LL(), [1,2,3])
	return U.to_gate()

def get3RRR():
	U = QuantumCircuit(2, name="3RRR")
	U.ry(-1.5707963705062866, 0)
	U.ry(1.5707963705062866, 1)
	return U.to_gate()

def get3RLL():
	U = QuantumCircuit(2, name="3RLL")
	U.ry(-1.5707963705062866, 0)
	U.ry(-1.5707963705062866, 1)
	return U.to_gate()

def get3RLR():
	U = QuantumCircuit(2, name="3RLR")
	U.ry(1.5707963705062866, 0)
	U.ry(1.5707963705062866, 1)
	return U.to_gate()

def get1R():
	U = QuantumCircuit(4, name="1R")
	U.ry(-0.3398369550704956, 0)
	U.x(0)
	U.append(get2RL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get2RR().control(1), [0,1,2,3])
	return U.to_gate()

def get2RR():
	U = QuantumCircuit(3, name="2RR")
	U.ry(1.5707963705062866, 0)
	U.append(get3RRR(), [1,2])
	return U.to_gate()

def get2LL():
	U = QuantumCircuit(3, name="2LL")
	U.ry(-1.5707963705062866, 0)
	U.append(get3RRR(), [1,2])
	return U.to_gate()

def get2RL():
	U = QuantumCircuit(3, name="2RL")
	U.x(0)
	U.append(get3RLL().control(1), [0,1,2])
	U.x(0)
	U.append(get3RLR().control(1), [0,1,2])
	return U.to_gate()

def get0():
	U = QuantumCircuit(5, name="0")
	U.ry(0.5235987901687622, 0)
	U.x(0)
	U.append(get1L().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get1R().control(1), [0,1,2,3,4])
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
circuits[0].append(get0(), [0,1,2,3,4])

for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)

#expanded = circuits[0].decompose(reps=2)   # Esto es para pintar el circuit. A mayor reps, más detalla.
#print(expanded)