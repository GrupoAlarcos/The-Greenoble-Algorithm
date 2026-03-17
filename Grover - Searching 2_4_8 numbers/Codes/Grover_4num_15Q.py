from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 15
outputQubits = 15
shots = 1024
	
circuits = [QuantumCircuit(qubits, qubits),]
ALGORITHM = "Grover"
	  
ONE = [0, 1]
ZERO = [1, 0]

expected = [(0, 0.25),(16384, 0.25),(16385, 0.25),(32767, 0.25),]

ORIGINAL_QUBITS = 15
SPLIT = False
def oracle_0() :	 # Looks for 0
	U = QuantumCircuit(15)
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
	U.x(10)
	U.x(11)
	U.x(12)
	U.x(13)
	U.x(14)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 14)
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
	U.x(10)
	U.x(11)
	U.x(12)
	U.x(13)
	U.x(14)
	return U
def oracle_1() :	 # Looks for 16384
	U = QuantumCircuit(15)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	U.x(10)
	U.x(11)
	U.x(12)
	U.x(13)
	U.x(14)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 14)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	U.x(10)
	U.x(11)
	U.x(12)
	U.x(13)
	U.x(14)
	return U
def oracle_2() :	 # Looks for 16385
	U = QuantumCircuit(15)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	U.x(10)
	U.x(11)
	U.x(12)
	U.x(13)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 14)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.x(5)
	U.x(6)
	U.x(7)
	U.x(8)
	U.x(9)
	U.x(10)
	U.x(11)
	U.x(12)
	U.x(13)
	return U
def oracle_3() :	 # Looks for 32767
	U = QuantumCircuit(15)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 14)
	return U
def diffuser() :
	U = QuantumCircuit(15)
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
	U.h(10)
	U.h(11)
	U.h(12)
	U.h(13)
	U.h(14)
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
	U.x(10)
	U.x(11)
	U.x(12)
	U.x(13)
	U.x(14)
	U.mcp(pi, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13], 14)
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
	U.x(10)
	U.x(11)
	U.x(12)
	U.x(13)
	U.x(14)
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
	U.h(10)
	U.h(11)
	U.h(12)
	U.h(13)
	U.h(14)
	return U


for i in range(0, len(circuits)) :
	for j in range (0, qubits) :
		circuits[i].h(j)

for i in range (0, 71) :
	circuits[0].append(oracle_0(), [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14])
	circuits[0].append(oracle_1(), [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14])
	circuits[0].append(oracle_2(), [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14])
	circuits[0].append(oracle_3(), [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14])
	circuits[0].append(diffuser(), [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14])


startQubit = qubits-outputQubits
for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)

#expanded = circuits[0].decompose(reps=2)   # Esto es para pintar el circuit. A mayor reps, más detalla.
#print(expanded)