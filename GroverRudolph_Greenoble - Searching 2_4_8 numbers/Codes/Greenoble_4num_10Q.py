from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import time
from math import pi

qubits = 10
shots = 1024
	
circuits = [QuantumCircuit(qubits, qubits)]
ALGORITHM = "Greenoble"
	  
ONE = [0, 1]
ZERO = [1, 0]

expected = [(0, 0.25),(512, 0.25),(513, 0.25),(1023, 0.25),]

ORIGINAL_QUBITS = 10
SPLIT = False
def get1L():
	U = QuantumCircuit(9, name="1L")
	U.ry(-1.5707963705062866, 0)
	U.append(get2LL(), [1,2,3,4,5,6,7,8])
	return U.to_gate()

def get8RRRRRRRR():
	U = QuantumCircuit(2, name="8RRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.ry(1.5707963705062866, 1)
	return U.to_gate()

def get8LLLLLLLL():
	U = QuantumCircuit(2, name="8LLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.ry(-1.5707963705062866, 1)
	return U.to_gate()

def get8RLLLLLLL():
	U = QuantumCircuit(2, name="8RLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def get7RRRRRRR():
	U = QuantumCircuit(3, name="7RRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get8RRRRRRRR(), [1,2])
	return U.to_gate()

def get7LLLLLLL():
	U = QuantumCircuit(3, name="7LLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get8LLLLLLLL(), [1,2])
	return U.to_gate()

def get7RLLLLLL():
	U = QuantumCircuit(3, name="7RLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get8RLLLLLLL(), [1,2])
	return U.to_gate()

def get6RRRRRR():
	U = QuantumCircuit(4, name="6RRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get7RRRRRRR(), [1,2,3])
	return U.to_gate()

def get6RLLLLL():
	U = QuantumCircuit(4, name="6RLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get7RLLLLLL(), [1,2,3])
	return U.to_gate()

def get6LLLLLL():
	U = QuantumCircuit(4, name="6LLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get7LLLLLLL(), [1,2,3])
	return U.to_gate()

def get5RLLLL():
	U = QuantumCircuit(5, name="5RLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get6RLLLLL(), [1,2,3,4])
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

def get0():
	U = QuantumCircuit(10, name="0")
	U.ry(0.5235987901687622, 0)
	U.x(0)
	U.append(get1L().control(1), [0,1,2,3,4,5,6,7,8,9])
	U.x(0)
	U.append(get1R().control(1), [0,1,2,3,4,5,6,7,8,9])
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

def get4RLLL():
	U = QuantumCircuit(6, name="4RLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get5RLLLL(), [1,2,3,4,5])
	return U.to_gate()

def get1R():
	U = QuantumCircuit(9, name="1R")
	U.ry(-0.3398369550704956, 0)
	U.x(0)
	U.append(get2RL().control(1), [0,1,2,3,4,5,6,7,8])
	U.x(0)
	U.append(get2RR().control(1), [0,1,2,3,4,5,6,7,8])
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

def get3RLL():
	U = QuantumCircuit(7, name="3RLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get4RLLL(), [1,2,3,4,5,6])
	return U.to_gate()

def get2RR():
	U = QuantumCircuit(8, name="2RR")
	U.ry(1.5707963705062866, 0)
	U.append(get3RRR(), [1,2,3,4,5,6,7])
	return U.to_gate()

def get2RL():
	U = QuantumCircuit(8, name="2RL")
	U.ry(-1.5707963705062866, 0)
	U.append(get3RLL(), [1,2,3,4,5,6,7])
	return U.to_gate()

def get2LL():
	U = QuantumCircuit(8, name="2LL")
	U.ry(-1.5707963705062866, 0)
	U.append(get3LLL(), [1,2,3,4,5,6,7])
	return U.to_gate()




for i in range(0, len(circuits)) :
	for j in range (0, qubits) :
		circuits[i].h(j)

circuits[0].append(get0(), [0,1,2,3,4,5,6,7,8,9])

for i in range(0, len(circuits)) :
	for j in range(0, qubits) :
		circuits[i].measure(j, qubits-j-1)