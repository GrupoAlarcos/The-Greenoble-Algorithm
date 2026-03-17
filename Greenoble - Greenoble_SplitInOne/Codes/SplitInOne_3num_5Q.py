from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 15
outputQubits = 15
shots = 1024

expected = [(1, 0.3333333333333333),(16, 0.3333333333333333),(29, 0.3333333333333333),]

circuits = [QuantumCircuit(qubits, qubits),]
ALGORITHM = "Grenoble parallel"

ONE = [0, 1]
ZERO = [1, 0]

ORIGINAL_QUBITS = 5
SPLIT = False


# Functions for getting the value 1

def getv0_0():
    U = QuantumCircuit(5, name="v0_0")
    U.ry(-1.5707963705062866, 0)
    U.append(getv0_1L(), [1,2,3,4])
    return U.to_gate()

def getv0_1L():
    U = QuantumCircuit(4, name="v0_1L")
    U.ry(-1.5707963705062866, 0)
    U.append(getv0_2LL(), [1,2,3])
    return U.to_gate()

def getv0_3LLL():
    U = QuantumCircuit(2, name="v0_3LLL")
    U.ry(-1.5707963705062866, 0)
    U.ry(1.5707963705062866, 1)
    return U.to_gate()

def getv0_2LL():
    U = QuantumCircuit(3, name="v0_2LL")
    U.ry(-1.5707963705062866, 0)
    U.append(getv0_3LLL(), [1,2])
    return U.to_gate()


# Functions for getting the value 16

def getv1_0():
    U = QuantumCircuit(5, name="v1_0")
    U.ry(1.5707963705062866, 0)
    U.append(getv1_1R(), [1,2,3,4])
    return U.to_gate()

def getv1_1R():
    U = QuantumCircuit(4, name="v1_1R")
    U.ry(-1.5707963705062866, 0)
    U.append(getv1_2RL(), [1,2,3])
    return U.to_gate()

def getv1_3RLL():
    U = QuantumCircuit(2, name="v1_3RLL")
    U.ry(-1.5707963705062866, 0)
    U.ry(-1.5707963705062866, 1)
    return U.to_gate()

def getv1_2RL():
    U = QuantumCircuit(3, name="v1_2RL")
    U.ry(-1.5707963705062866, 0)
    U.append(getv1_3RLL(), [1,2])
    return U.to_gate()


# Functions for getting the value 29

def getv2_0():
    U = QuantumCircuit(5, name="v2_0")
    U.ry(1.5707963705062866, 0)
    U.append(getv2_1R(), [1,2,3,4])
    return U.to_gate()

def getv2_1R():
    U = QuantumCircuit(4, name="v2_1R")
    U.ry(1.5707963705062866, 0)
    U.append(getv2_2RR(), [1,2,3])
    return U.to_gate()

def getv2_3RRR():
    U = QuantumCircuit(2, name="v2_3RRR")
    U.ry(-1.5707963705062866, 0)
    U.ry(1.5707963705062866, 1)
    return U.to_gate()

def getv2_2RR():
    U = QuantumCircuit(3, name="v2_2RR")
    U.ry(1.5707963705062866, 0)
    U.append(getv2_3RRR(), [1,2])
    return U.to_gate()

for i in range(0, len(circuits)) :
	for j in range (0, qubits) :
		circuits[i].h(j)

circuits[0].append(getv0_0(), [0,1,2,3,4])
circuits[0].append(getv1_0(), [5,6,7,8,9])
circuits[0].append(getv2_0(), [10,11,12,13,14])

startQubit = qubits-outputQubits

for i in range(0, len(circuits)) :
    for j in range(startQubit, qubits) :
        circuits[i].measure(j, qubits-j-1)

# expanded = circuits[0].decompose(reps=2)
# print(expanded)