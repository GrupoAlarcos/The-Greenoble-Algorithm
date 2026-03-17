from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from math import pi

qubits = 15
outputQubits = 15
shots = 1024
	
circuits = [QuantumCircuit(qubits, qubits)]
ALGORITHM = "Greenoble"
	  
ONE = [0, 1]
ZERO = [1, 0]

expected = [(0, 0.125),(8192, 0.125),(8193, 0.125),(16384, 0.125),(16385, 0.125),(24576, 0.125),(24577, 0.125),(32767, 0.125),]

ORIGINAL_QUBITS = 15
SPLIT = False
def get11RLLLLLLLLLL():
	U = QuantumCircuit(4, name="11RLLLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get12LRLLLLLLLLLL(), [1,2,3])
	return U.to_gate()

def get11RRRRRRRRRRR():
	U = QuantumCircuit(4, name="11RRRRRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get12RRRRRRRRRRRR(), [1,2,3])
	return U.to_gate()

def get11LLLLLLLLLLL():
	U = QuantumCircuit(4, name="11LLLLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get12LLLLLLLLLLLL(), [1,2,3])
	return U.to_gate()

def get13RRLLLLLLLLLLL():
	U = QuantumCircuit(2, name="13RRLLLLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	return U.to_gate()

def get13RRRRRRRRRRRRR():
	U = QuantumCircuit(2, name="13RRRRRRRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.ry(1.5707963705062866, 1)
	return U.to_gate()

def get13LLLLLLLLLLLLL():
	U = QuantumCircuit(2, name="13LLLLLLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.ry(-1.5707963705062866, 1)
	return U.to_gate()

def get10RLLLLLLLLL():
	U = QuantumCircuit(5, name="10RLLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get11RLLLLLLLLLL(), [1,2,3,4])
	return U.to_gate()

def get10LLLLLLLLLL():
	U = QuantumCircuit(5, name="10LLLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get11LLLLLLLLLLL(), [1,2,3,4])
	return U.to_gate()

def get10RRRRRRRRRR():
	U = QuantumCircuit(5, name="10RRRRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get11RRRRRRRRRRR(), [1,2,3,4])
	return U.to_gate()

def get8RLLLLLLL():
	U = QuantumCircuit(7, name="8RLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get9LRLLLLLLL(), [1,2,3,4,5,6])
	return U.to_gate()

def get8LLLLLLLL():
	U = QuantumCircuit(7, name="8LLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get9LLLLLLLLL(), [1,2,3,4,5,6])
	return U.to_gate()

def get8RRRRRRRR():
	U = QuantumCircuit(7, name="8RRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get9RRRRRRRRR(), [1,2,3,4,5,6])
	return U.to_gate()

def get1R():
	U = QuantumCircuit(14, name="1R")
	U.ry(0.2013579159975052, 0)
	U.x(0)
	U.append(get2RL().control(1), [0,1,2,3,4,5,6,7,8,9,10,11,12,13])
	U.x(0)
	U.append(get2RR().control(1), [0,1,2,3,4,5,6,7,8,9,10,11,12,13])
	return U.to_gate()

def get2RR():
	U = QuantumCircuit(13, name="2RR")
	U.ry(-0.3398369550704956, 0)
	U.x(0)
	U.append(get3RRL().control(1), [0,1,2,3,4,5,6,7,8,9,10,11,12])
	U.x(0)
	U.append(get3RRR().control(1), [0,1,2,3,4,5,6,7,8,9,10,11,12])
	return U.to_gate()

def get6LLLLLL():
	U = QuantumCircuit(9, name="6LLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get7LLLLLLL(), [1,2,3,4,5,6,7,8])
	return U.to_gate()

def get6LRLLLL():
	U = QuantumCircuit(9, name="6LRLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get7LRLLLLL(), [1,2,3,4,5,6,7,8])
	return U.to_gate()

def get6RRRRRR():
	U = QuantumCircuit(9, name="6RRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get7RRRRRRR(), [1,2,3,4,5,6,7,8])
	return U.to_gate()

def get4LRLL():
	U = QuantumCircuit(11, name="4LRLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get5RRLLL(), [1,2,3,4,5,6,7,8,9,10])
	return U.to_gate()

def get4LLLL():
	U = QuantumCircuit(11, name="4LLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get5LLLLL(), [1,2,3,4,5,6,7,8,9,10])
	return U.to_gate()

def get4RRRR():
	U = QuantumCircuit(11, name="4RRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get5RRRRR(), [1,2,3,4,5,6,7,8,9,10])
	return U.to_gate()

def get0():
	U = QuantumCircuit(15, name="0")
	U.ry(0.252680242061615, 0)
	U.x(0)
	U.append(get1L().control(1), [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14])
	U.x(0)
	U.append(get1R().control(1), [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14])
	return U.to_gate()

def get2RL():
	U = QuantumCircuit(13, name="2RL")
	U.ry(-1.5707963705062866, 0)
	U.append(get3RRL(), [1,2,3,4,5,6,7,8,9,10,11,12])
	return U.to_gate()

def get2LL():
	U = QuantumCircuit(13, name="2LL")
	U.ry(-1.5707963705062866, 0)
	U.append(get3LLL(), [1,2,3,4,5,6,7,8,9,10,11,12])
	return U.to_gate()

def get12RRRRRRRRRRRR():
	U = QuantumCircuit(3, name="12RRRRRRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get13RRRRRRRRRRRRR(), [1,2])
	return U.to_gate()

def get12LRLLLLLLLLLL():
	U = QuantumCircuit(3, name="12LRLLLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get13RRLLLLLLLLLLL(), [1,2])
	return U.to_gate()

def get12LLLLLLLLLLLL():
	U = QuantumCircuit(3, name="12LLLLLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get13LLLLLLLLLLLLL(), [1,2])
	return U.to_gate()

def get9LRLLLLLLL():
	U = QuantumCircuit(6, name="9LRLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get10RLLLLLLLLL(), [1,2,3,4,5])
	return U.to_gate()

def get9LLLLLLLLL():
	U = QuantumCircuit(6, name="9LLLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get10LLLLLLLLLL(), [1,2,3,4,5])
	return U.to_gate()

def get9RRRRRRRRR():
	U = QuantumCircuit(6, name="9RRRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get10RRRRRRRRRR(), [1,2,3,4,5])
	return U.to_gate()

def get7RRRRRRR():
	U = QuantumCircuit(8, name="7RRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get8RRRRRRRR(), [1,2,3,4,5,6,7])
	return U.to_gate()

def get7LRLLLLL():
	U = QuantumCircuit(8, name="7LRLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get8RLLLLLLL(), [1,2,3,4,5,6,7])
	return U.to_gate()

def get7LLLLLLL():
	U = QuantumCircuit(8, name="7LLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get8LLLLLLLL(), [1,2,3,4,5,6,7])
	return U.to_gate()

def get5LLLLL():
	U = QuantumCircuit(10, name="5LLLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get6LLLLLL(), [1,2,3,4,5,6,7,8,9])
	return U.to_gate()

def get5RRRRR():
	U = QuantumCircuit(10, name="5RRRRR")
	U.ry(1.5707963705062866, 0)
	U.append(get6RRRRRR(), [1,2,3,4,5,6,7,8,9])
	return U.to_gate()

def get5RRLLL():
	U = QuantumCircuit(10, name="5RRLLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get6LRLLLL(), [1,2,3,4,5,6,7,8,9])
	return U.to_gate()

def get1L():
	U = QuantumCircuit(14, name="1L")
	U.ry(0.33983689546585083, 0)
	U.x(0)
	U.append(get2LL().control(1), [0,1,2,3,4,5,6,7,8,9,10,11,12,13])
	U.x(0)
	U.append(get2RL().control(1), [0,1,2,3,4,5,6,7,8,9,10,11,12,13])
	return U.to_gate()

def get3RRR():
	U = QuantumCircuit(12, name="3RRR")
	U.ry(1.5707963705062866, 0)
	U.append(get4RRRR(), [1,2,3,4,5,6,7,8,9,10,11])
	return U.to_gate()

def get3RRL():
	U = QuantumCircuit(12, name="3RRL")
	U.ry(-1.5707963705062866, 0)
	U.append(get4LRLL(), [1,2,3,4,5,6,7,8,9,10,11])
	return U.to_gate()

def get3LLL():
	U = QuantumCircuit(12, name="3LLL")
	U.ry(-1.5707963705062866, 0)
	U.append(get4LLLL(), [1,2,3,4,5,6,7,8,9,10,11])
	return U.to_gate()




for i in range(0, len(circuits)) :
	for j in range (0, qubits) :
		circuits[i].h(j)

circuits[0].append(get0(), [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14])

startQubit = qubits-outputQubits
for i in range(0, len(circuits)) :
	for j in range(startQubit, qubits) :
		circuits[i].measure(j, qubits-j-1)
