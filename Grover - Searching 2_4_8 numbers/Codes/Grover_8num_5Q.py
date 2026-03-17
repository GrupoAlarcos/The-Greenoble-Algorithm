from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 5
shots = 1024
	
circuits = [QuantumCircuit(qubits, qubits),]
ALGORITHM = "Grover"
	  
ONE = [0, 1]
ZERO = [1, 0]

expected = [(0, 0.125),(7, 0.125),(8, 0.125),(14, 0.125),(15, 0.125),(23, 0.125),(24, 0.125),(31, 0.125),]

ORIGINAL_QUBITS = 5
SPLIT = False
def oracle_0() :	 # Looks for 0
	U = QuantumCircuit(5)
	U.x(0)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	U.x(0)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	return U
def oracle_1() :	 # Looks for 7
	U = QuantumCircuit(5)
	U.x(0)
	U.x(1)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	U.x(0)
	U.x(1)
	return U
def oracle_2() :	 # Looks for 8
	U = QuantumCircuit(5)
	U.x(0)
	U.x(2)
	U.x(3)
	U.x(4)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	U.x(0)
	U.x(2)
	U.x(3)
	U.x(4)
	return U
def oracle_3() :	 # Looks for 14
	U = QuantumCircuit(5)
	U.x(0)
	U.x(4)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	U.x(0)
	U.x(4)
	return U
def oracle_4() :	 # Looks for 15
	U = QuantumCircuit(5)
	U.x(0)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	U.x(0)
	return U
def oracle_5() :	 # Looks for 23
	U = QuantumCircuit(5)
	U.x(1)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	U.x(1)
	return U
def oracle_6() :	 # Looks for 24
	U = QuantumCircuit(5)
	U.x(2)
	U.x(3)
	U.x(4)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	U.x(2)
	U.x(3)
	U.x(4)
	return U
def oracle_7() :	 # Looks for 31
	U = QuantumCircuit(5)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	return U
def diffuser() :
	U = QuantumCircuit(5)
	U.h(0)
	U.h(1)
	U.h(2)
	U.h(3)
	U.h(4)
	U.x(0)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.h(4)
	U.mcx([0, 1, 2, 3], 4)
	U.h(4)
	U.x(0)
	U.x(1)
	U.x(2)
	U.x(3)
	U.x(4)
	U.h(0)
	U.h(1)
	U.h(2)
	U.h(3)
	U.h(4)
	return U


for i in range(0, len(circuits)) :
	for j in range (0, qubits) :
		circuits[i].h(j)

for i in range (0, 1) :
	circuits[0].append(oracle_0(), [0,1,2,3,4])
	circuits[0].append(oracle_1(), [0,1,2,3,4])
	circuits[0].append(oracle_2(), [0,1,2,3,4])
	circuits[0].append(oracle_3(), [0,1,2,3,4])
	circuits[0].append(oracle_4(), [0,1,2,3,4])
	circuits[0].append(oracle_5(), [0,1,2,3,4])
	circuits[0].append(oracle_6(), [0,1,2,3,4])
	circuits[0].append(oracle_7(), [0,1,2,3,4])
	circuits[0].append(diffuser(), [0,1,2,3,4])


for i in range(0, len(circuits)) :
	for j in range(0, qubits) :
		circuits[i].measure(j, qubits-j-1)

decomposed = circuits[0].decompose()
print(circuits[0])
print(decomposed)
print("Puertas del circuito descompuesto:", decomposed.count_ops())
print("Número de puertas del circuito descompuesto:", sum(decomposed.count_ops().values()))
print("Depth del circuito descompuesto:", decomposed.depth())