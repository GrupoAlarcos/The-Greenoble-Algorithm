from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 10
shots = 1024
	
circuits = [QuantumCircuit(qubits, qubits),]
ALGORITHM = "Grover"
	  
ONE = [0, 1]
ZERO = [1, 0]

expected = [(0, 0.25),(512, 0.25),(513, 0.25),(1023, 0.25),]

ORIGINAL_QUBITS = 10
SPLIT = False
def oracle_0() :	 # Looks for 0
	U = QuantumCircuit(10)
	U.x(0)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8], 9)
	U.x(0)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	return U
def oracle_1() :	 # Looks for 512
	U = QuantumCircuit(10)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8], 9)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	return U
def oracle_2() :	 # Looks for 513
	U = QuantumCircuit(10)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8], 9)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	return U
def oracle_3() :	 # Looks for 1023
	U = QuantumCircuit(10)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8], 9)
	return U
def diffuser() :
	U = QuantumCircuit(10)
	U.h(0)
	U.h(1)
	U.h(2)
	U.h(3)
	U.h(4)
	U.h(5)
	U.h(6)
	U.h(7)
	U.h(8)
	U.h(9)
	U.x(0)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8], 9)
	U.x(0)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	U.h(0)
	U.h(1)
	U.h(2)
	U.h(3)
	U.h(4)
	U.h(5)
	U.h(6)
	U.h(7)
	U.h(8)
	U.h(9)
	return U


for i in range(0, len(circuits)) :
	for j in range (0, qubits) :
		circuits[i].h(j)

for i in range (0, 12) :
	circuits[0].append(oracle_0(), [0,1,2,3,4,5,6,7,8,9])
	circuits[0].append(oracle_1(), [0,1,2,3,4,5,6,7,8,9])
	circuits[0].append(oracle_2(), [0,1,2,3,4,5,6,7,8,9])
	circuits[0].append(oracle_3(), [0,1,2,3,4,5,6,7,8,9])
	circuits[0].append(diffuser(), [0,1,2,3,4,5,6,7,8,9])


for i in range(0, len(circuits)) :
	for j in range(0, qubits) :
		circuits[i].measure(j, qubits-j-1)
