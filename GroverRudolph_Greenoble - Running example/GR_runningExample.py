from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 4
outputQubits = 4
shots = 1024

expected = [(0, 0.24974974974974976),(1, 0.24974974974974976),(8, 0.2502502502502503),(9, 0.2502502502502503),]
	
circuits = [QuantumCircuit(qubits, qubits)]
ALGORITHM = "Grover and Rudolph"

def get0():
	U = QuantumCircuit(4, name="0")
	U.ry(0.001001000520773232, 0)
	U.x(0)
	U.append(get1L().control(1), [0,1,2,3])
	U.x(0)
	U.append(get1R().control(1), [0,1,2,3])
	return U.to_gate()

def get1L():
	U = QuantumCircuit(3, name="1L")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get2LL().control(1), [0,1,2])
	U.x(0)
	U.append(get2LR().control(1), [0,1,2])
	return U.to_gate()

def get1R():
	U = QuantumCircuit(3, name="1R")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get2RL().control(1), [0,1,2])
	U.x(0)
	U.append(get2RR().control(1), [0,1,2])
	return U.to_gate()

def get2LL():
	U = QuantumCircuit(2, name="2LL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.cry(0.0, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get2LR():
	U = QuantumCircuit(2, name="2LR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get2RR():
	U = QuantumCircuit(2, name="2RR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get2RL():
	U = QuantumCircuit(2, name="2RL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.cry(0.0, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()


startQubit = qubits-outputQubits

for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].h(j)
circuits[0].append(get0(), [0,1,2,3])

for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)

#expanded = circuits[0].decompose(reps=2)  
#print(expanded)