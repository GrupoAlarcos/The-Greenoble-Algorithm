from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import time
from math import pi

qubits = 10
shots = 1024
	
circuits = [QuantumCircuit(qubits, qubits)]
ALGORITHM = "Grover and Rudolph"
	  
ONE = [0, 1]
ZERO = [1, 0]

expected = [(0, 0.25),(512, 0.25),(513, 0.25),(1023, 0.25),]

ORIGINAL_QUBITS = 10
SPLIT = False
def get8LRLLLLRR():
	U = QuantumCircuit(2, name="8LRLLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLLLRL():
	U = QuantumCircuit(2, name="8LRLLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLRRLL():
	U = QuantumCircuit(2, name="8LRLLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLLRRL():
	U = QuantumCircuit(2, name="8RLRLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRLRLL():
	U = QuantumCircuit(2, name="8LLRRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLLRRR():
	U = QuantumCircuit(2, name="8RLRLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLRLRL():
	U = QuantumCircuit(2, name="8LRRLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRRRRR():
	U = QuantumCircuit(2, name="8RLRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRLLLR():
	U = QuantumCircuit(2, name="8RLLRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRLLLL():
	U = QuantumCircuit(2, name="8RLLRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRLRLL():
	U = QuantumCircuit(2, name="8RRLRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRLRLR():
	U = QuantumCircuit(2, name="8RRLRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRRRRL():
	U = QuantumCircuit(2, name="8RLRRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLRLRR():
	U = QuantumCircuit(2, name="8LRRLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLRRRR():
	U = QuantumCircuit(2, name="8LLLLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLRRRL():
	U = QuantumCircuit(2, name="8LLLLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRLRLR():
	U = QuantumCircuit(2, name="8LLRRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRLLRL():
	U = QuantumCircuit(2, name="8RRRRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRRRLL():
	U = QuantumCircuit(2, name="8RRRRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRLLRR():
	U = QuantumCircuit(2, name="8RRRRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLRRLR():
	U = QuantumCircuit(2, name="8LRLLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRRRLR():
	U = QuantumCircuit(2, name="8RRRRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRRRLL():
	U = QuantumCircuit(2, name="8RLRRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRLLRL():
	U = QuantumCircuit(2, name="8RLLRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRLLRR():
	U = QuantumCircuit(2, name="8RLRRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRRRLL():
	U = QuantumCircuit(2, name="8RLLRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRRRLR():
	U = QuantumCircuit(2, name="8RLLRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRRRLR():
	U = QuantumCircuit(2, name="8RLRRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRLLRR():
	U = QuantumCircuit(2, name="8RLLRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLLRRR():
	U = QuantumCircuit(2, name="8RRRLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRLLRL():
	U = QuantumCircuit(2, name="8RLRRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLLRRL():
	U = QuantumCircuit(2, name="8RRRLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLLLRL():
	U = QuantumCircuit(2, name="8LLLLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLLLRR():
	U = QuantumCircuit(2, name="8LLLLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRLLLL():
	U = QuantumCircuit(2, name="8RRLRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLRRLR():
	U = QuantumCircuit(2, name="8LLLLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLRRLL():
	U = QuantumCircuit(2, name="8LLLLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRRLRR():
	U = QuantumCircuit(2, name="8LLLRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRRLRL():
	U = QuantumCircuit(2, name="8LLLRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLRRRL():
	U = QuantumCircuit(2, name="8LRLLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLRRRR():
	U = QuantumCircuit(2, name="8LRLLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLLLLL():
	U = QuantumCircuit(2, name="8RLRLLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRRLLL():
	U = QuantumCircuit(2, name="8RRRRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRRLLR():
	U = QuantumCircuit(2, name="8RRRRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLLRLL():
	U = QuantumCircuit(2, name="8RLLLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLLRLR():
	U = QuantumCircuit(2, name="8RLLLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLRLRL():
	U = QuantumCircuit(2, name="8LLRLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLRLRR():
	U = QuantumCircuit(2, name="8LLRLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLLLLR():
	U = QuantumCircuit(2, name="8RLRLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLRLLL():
	U = QuantumCircuit(2, name="8LRLLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRLRRR():
	U = QuantumCircuit(2, name="8RRLRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLRLLR():
	U = QuantumCircuit(2, name="8LRLLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLRLLR():
	U = QuantumCircuit(2, name="8LLRLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLLLRR():
	U = QuantumCircuit(2, name="8RLRLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRRRRL():
	U = QuantumCircuit(2, name="8RRRRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLRRLL():
	U = QuantumCircuit(2, name="8RLRLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRRRRR():
	U = QuantumCircuit(2, name="8RRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLLLRL():
	U = QuantumCircuit(2, name="8RLRLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLRRLR():
	U = QuantumCircuit(2, name="8RLRLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLRLLL():
	U = QuantumCircuit(2, name="8LLRLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRLLLR():
	U = QuantumCircuit(2, name="8RLRRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRRRRL():
	U = QuantumCircuit(2, name="8RLLRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRLLLL():
	U = QuantumCircuit(2, name="8RLRRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRRRRR():
	U = QuantumCircuit(2, name="8RLLRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLLRLL():
	U = QuantumCircuit(2, name="8RRRLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLLRLR():
	U = QuantumCircuit(2, name="8RRRLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLLLLL():
	U = QuantumCircuit(2, name="8LLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.cry(-1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRLRRL():
	U = QuantumCircuit(2, name="8RRLRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLLLLR():
	U = QuantumCircuit(2, name="8LLLLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRRLLL():
	U = QuantumCircuit(2, name="8LLLRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRRLLR():
	U = QuantumCircuit(2, name="8LLLRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLRLLL():
	U = QuantumCircuit(2, name="8RRLLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLRLLR():
	U = QuantumCircuit(2, name="8RRLLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRRLRR():
	U = QuantumCircuit(2, name="8RRRRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLLRLR():
	U = QuantumCircuit(2, name="8LRLLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLLRLL():
	U = QuantumCircuit(2, name="8LRLLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRRRRL():
	U = QuantumCircuit(2, name="8LRLRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLLRRR():
	U = QuantumCircuit(2, name="8RLLLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLLRRL():
	U = QuantumCircuit(2, name="8RLLLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRRLRL():
	U = QuantumCircuit(2, name="8RRRRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLLLLR():
	U = QuantumCircuit(2, name="8RRRLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRRRRR():
	U = QuantumCircuit(2, name="8LRLRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLLLLL():
	U = QuantumCircuit(2, name="8RRRLLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRRLLL():
	U = QuantumCircuit(2, name="8RLLRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRRRLR():
	U = QuantumCircuit(2, name="8LLRRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRRRLL():
	U = QuantumCircuit(2, name="8LLRRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRRLLR():
	U = QuantumCircuit(2, name="8RLLRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLLRRL():
	U = QuantumCircuit(2, name="8LRLLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRRLRR():
	U = QuantumCircuit(2, name="8LRRRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLLRRL():
	U = QuantumCircuit(2, name="8LLLLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRRLRL():
	U = QuantumCircuit(2, name="8LRRRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLLRRR():
	U = QuantumCircuit(2, name="8LLLLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLRLRL():
	U = QuantumCircuit(2, name="8RRLLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLRLRR():
	U = QuantumCircuit(2, name="8RRLLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRRLRL():
	U = QuantumCircuit(2, name="8RLRRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRRLRR():
	U = QuantumCircuit(2, name="8RLRRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRRLLL():
	U = QuantumCircuit(2, name="8LRLRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRLLRL():
	U = QuantumCircuit(2, name="8LLRRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRLLRR():
	U = QuantumCircuit(2, name="8LLRRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRRLLR():
	U = QuantumCircuit(2, name="8LRLRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLLRLR():
	U = QuantumCircuit(2, name="8LLLLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRRLRR():
	U = QuantumCircuit(2, name="8RLLRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLRRRL():
	U = QuantumCircuit(2, name="8RRLLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLRRRR():
	U = QuantumCircuit(2, name="8RRLLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRRLRL():
	U = QuantumCircuit(2, name="8RLLRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRRLLL():
	U = QuantumCircuit(2, name="8LRRRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRRLLR():
	U = QuantumCircuit(2, name="8LRRRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLLRRR():
	U = QuantumCircuit(2, name="8LRLLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLLRLL():
	U = QuantumCircuit(2, name="8LLLLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRLRRL():
	U = QuantumCircuit(2, name="8LLRRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRLRRR():
	U = QuantumCircuit(2, name="8LLRRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRRRLR():
	U = QuantumCircuit(2, name="8LLLRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLLLRL():
	U = QuantumCircuit(2, name="8RRRLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRRLLR():
	U = QuantumCircuit(2, name="8RLRRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLRRLL():
	U = QuantumCircuit(2, name="8RRRLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLLLRR():
	U = QuantumCircuit(2, name="8RRRLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRRLLL():
	U = QuantumCircuit(2, name="8RLRRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLRRLR():
	U = QuantumCircuit(2, name="8RRRLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLLLLR():
	U = QuantumCircuit(2, name="8LRLLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRRLRR():
	U = QuantumCircuit(2, name="8LRLRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRRLRL():
	U = QuantumCircuit(2, name="8LRLRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRLLLL():
	U = QuantumCircuit(2, name="8LLRRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRLLLR():
	U = QuantumCircuit(2, name="8LLRRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRRRRL():
	U = QuantumCircuit(2, name="8LLLRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRRRRR():
	U = QuantumCircuit(2, name="8LLLRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLLRLL():
	U = QuantumCircuit(2, name="8LRRLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLLLLL():
	U = QuantumCircuit(2, name="8LRLLLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLLLLR():
	U = QuantumCircuit(2, name="8RLLLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLLRLR():
	U = QuantumCircuit(2, name="8RLRLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLLLLL():
	U = QuantumCircuit(2, name="8RLLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.cry(0.0, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLLRLL():
	U = QuantumCircuit(2, name="8RLRLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRRLLR():
	U = QuantumCircuit(2, name="8LLRRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLRLLL():
	U = QuantumCircuit(2, name="8RRRLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRRLLL():
	U = QuantumCircuit(2, name="8LLRRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRLRRL():
	U = QuantumCircuit(2, name="8LRLRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLRLLR():
	U = QuantumCircuit(2, name="8RRRLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRLRRR():
	U = QuantumCircuit(2, name="8LRLRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRRRRR():
	U = QuantumCircuit(2, name="8LRRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLLRLR():
	U = QuantumCircuit(2, name="8LRRLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRRRRL():
	U = QuantumCircuit(2, name="8LRRRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRRLRR():
	U = QuantumCircuit(2, name="8RRLRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRLLLR():
	U = QuantumCircuit(2, name="8LLLRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRRLRL():
	U = QuantumCircuit(2, name="8RRLRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRLLLL():
	U = QuantumCircuit(2, name="8LLLRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLLLLL():
	U = QuantumCircuit(2, name="8LLRLLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLRLRL():
	U = QuantumCircuit(2, name="8RLRLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLRRRL():
	U = QuantumCircuit(2, name="8RLLLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLRLRR():
	U = QuantumCircuit(2, name="8RLRLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLLLLR():
	U = QuantumCircuit(2, name="8LLRLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLRRRR():
	U = QuantumCircuit(2, name="8RLLLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRLLRR():
	U = QuantumCircuit(2, name="8LLLRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRRRLL():
	U = QuantumCircuit(2, name="8LLLRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRLLRL():
	U = QuantumCircuit(2, name="8LLLRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLLRRR():
	U = QuantumCircuit(2, name="8LRRLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRRRLR():
	U = QuantumCircuit(2, name="8LRRRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLLLRL():
	U = QuantumCircuit(2, name="8RRLLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLLRRL():
	U = QuantumCircuit(2, name="8LRRLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLRRLL():
	U = QuantumCircuit(2, name="8RRLLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLRRLR():
	U = QuantumCircuit(2, name="8RRLLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLLLRR():
	U = QuantumCircuit(2, name="8RRLLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLLLRL():
	U = QuantumCircuit(2, name="8RLLLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLLRRL():
	U = QuantumCircuit(2, name="8LLRLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLLRRR():
	U = QuantumCircuit(2, name="8LLRLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLRRLL():
	U = QuantumCircuit(2, name="8RLLLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLLLRR():
	U = QuantumCircuit(2, name="8RLLLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLRRLR():
	U = QuantumCircuit(2, name="8RLLLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLRRRL():
	U = QuantumCircuit(2, name="8RRRLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRRLRR():
	U = QuantumCircuit(2, name="8LLRRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRRLRL():
	U = QuantumCircuit(2, name="8LLRRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRLLLL():
	U = QuantumCircuit(2, name="8LRLRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLRRRR():
	U = QuantumCircuit(2, name="8RRRLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRLLLR():
	U = QuantumCircuit(2, name="8LRLRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRLLRL():
	U = QuantumCircuit(2, name="8LRRRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRLLRR():
	U = QuantumCircuit(2, name="8LRRRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRRRLL():
	U = QuantumCircuit(2, name="8LRRRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRRLLR():
	U = QuantumCircuit(2, name="8RRLRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRRLLL():
	U = QuantumCircuit(2, name="8RRLRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRLRRL():
	U = QuantumCircuit(2, name="8LLLRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLLRRR():
	U = QuantumCircuit(2, name="8RRLLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLLRRL():
	U = QuantumCircuit(2, name="8RRLLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLRLLL():
	U = QuantumCircuit(2, name="8RLLLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLRLLR():
	U = QuantumCircuit(2, name="8RLLLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLRLRL():
	U = QuantumCircuit(2, name="8RRRLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRRRRR():
	U = QuantumCircuit(2, name="8LLRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRLRLRR():
	U = QuantumCircuit(2, name="8RRRLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRRRRRL():
	U = QuantumCircuit(2, name="8LLRRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLLLLR():
	U = QuantumCircuit(2, name="8LRRLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLLLLL():
	U = QuantumCircuit(2, name="8LRRLLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRLLLR():
	U = QuantumCircuit(2, name="8LRRRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRLLRL():
	U = QuantumCircuit(2, name="8LRLRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRRRLL():
	U = QuantumCircuit(2, name="8LRLRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRLLRR():
	U = QuantumCircuit(2, name="8LRLRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRRRLR():
	U = QuantumCircuit(2, name="8LRLRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRLLLL():
	U = QuantumCircuit(2, name="8LRRRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLLLLR():
	U = QuantumCircuit(2, name="8RRLLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLLLLL():
	U = QuantumCircuit(2, name="8RRLLLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLLRLR():
	U = QuantumCircuit(2, name="8LLRLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLLRLL():
	U = QuantumCircuit(2, name="8LLRLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRLRRR():
	U = QuantumCircuit(2, name="8LLLRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRRRLR():
	U = QuantumCircuit(2, name="8RRLRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLRRLR():
	U = QuantumCircuit(2, name="8LRRLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLRRLL():
	U = QuantumCircuit(2, name="8LRRLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLLLRR():
	U = QuantumCircuit(2, name="8LRRLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLLLRL():
	U = QuantumCircuit(2, name="8LRRLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRLRRR():
	U = QuantumCircuit(2, name="8LRRRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLLRLL():
	U = QuantumCircuit(2, name="8RRLLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRLRRL():
	U = QuantumCircuit(2, name="8LRRRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRLLRL():
	U = QuantumCircuit(2, name="8RRLRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRLRRL():
	U = QuantumCircuit(2, name="8RRRRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRLRRR():
	U = QuantumCircuit(2, name="8RRRRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRLLRR():
	U = QuantumCircuit(2, name="8RRLRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRRRLL():
	U = QuantumCircuit(2, name="8RRLRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRLRRR():
	U = QuantumCircuit(2, name="8RLRRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRLRRL():
	U = QuantumCircuit(2, name="8RLRRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLLLRLR():
	U = QuantumCircuit(2, name="8RRLLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRLRLL():
	U = QuantumCircuit(2, name="8RRRRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRLRLR():
	U = QuantumCircuit(2, name="8LLLRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLRLRLL():
	U = QuantumCircuit(2, name="8LLLRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRLRLL():
	U = QuantumCircuit(2, name="8RLLRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRLRLR():
	U = QuantumCircuit(2, name="8LRRRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLRLRR():
	U = QuantumCircuit(2, name="8LRLLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRLLLR():
	U = QuantumCircuit(2, name="8RRLRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLRRRR():
	U = QuantumCircuit(2, name="8LRRLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRLRLR():
	U = QuantumCircuit(2, name="8RRRRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLLRLRL():
	U = QuantumCircuit(2, name="8LRLLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRRLRLL():
	U = QuantumCircuit(2, name="8LRRRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLRRRL():
	U = QuantumCircuit(2, name="8LRRLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLRRRR():
	U = QuantumCircuit(2, name="8LLRLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLRLRL():
	U = QuantumCircuit(2, name="8LLLLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLRLRR():
	U = QuantumCircuit(2, name="8RLLLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLRRRR():
	U = QuantumCircuit(2, name="8RLRLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLRRRL():
	U = QuantumCircuit(2, name="8RLRLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLLRLRL():
	U = QuantumCircuit(2, name="8RLLLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLRRRL():
	U = QuantumCircuit(2, name="8LLRLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLRLRR():
	U = QuantumCircuit(2, name="8LLLLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLRRLL():
	U = QuantumCircuit(2, name="8LLRLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLRLLR():
	U = QuantumCircuit(2, name="8RLRLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLLLRR():
	U = QuantumCircuit(2, name="8LLRLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLRRLR():
	U = QuantumCircuit(2, name="8LLRLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRLLLL():
	U = QuantumCircuit(2, name="8RRRRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRLRLLL():
	U = QuantumCircuit(2, name="8RLRLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRRRLLLR():
	U = QuantumCircuit(2, name="8RRRRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRLRLR():
	U = QuantumCircuit(2, name="8RLLRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLRLLLRL():
	U = QuantumCircuit(2, name="8LLRLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRLRLL():
	U = QuantumCircuit(2, name="8RLRRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLRRLRLR():
	U = QuantumCircuit(2, name="8RLRRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRLRLR():
	U = QuantumCircuit(2, name="8LRLRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRLRLRLL():
	U = QuantumCircuit(2, name="8LRLRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRLRRR():
	U = QuantumCircuit(2, name="8RLLRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RLLRLRRL():
	U = QuantumCircuit(2, name="8RLLRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLRLLR():
	U = QuantumCircuit(2, name="8LRRLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LRRLRLLL():
	U = QuantumCircuit(2, name="8LRRLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRRRRR():
	U = QuantumCircuit(2, name="8RRLRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8RRLRRRRL():
	U = QuantumCircuit(2, name="8RRLRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLRLLR():
	U = QuantumCircuit(2, name="8LLLLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get8LLLLRLLL():
	U = QuantumCircuit(2, name="8LLLLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	U.x(0)
	U.cry(1.5707963705062866, 0, 1)
	return U.to_gate()

def get7LLRLRRL():
	U = QuantumCircuit(3, name="7LLRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRLRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRLRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRRRRL():
	U = QuantumCircuit(3, name="7LRRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRRRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRRRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRLRLR():
	U = QuantumCircuit(3, name="7RLRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRLRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRLRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRLLLR():
	U = QuantumCircuit(3, name="7RRRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRLLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRLLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRLRLL():
	U = QuantumCircuit(3, name="7RLRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRLRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRLRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRRRRR():
	U = QuantumCircuit(3, name="7LRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRRRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRRRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRLLRR():
	U = QuantumCircuit(3, name="7LRRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRLLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRLLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRRRLR():
	U = QuantumCircuit(3, name="7RRRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRRRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRRRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRRRLR():
	U = QuantumCircuit(3, name="7LRRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRRRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRRRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRRRLL():
	U = QuantumCircuit(3, name="7LRRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRRRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRRRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRLLRL():
	U = QuantumCircuit(3, name="7LRRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRLLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRLLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRLRLR():
	U = QuantumCircuit(3, name="7LLRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRLRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRLRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLLRRL():
	U = QuantumCircuit(3, name="7LRLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLLRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLLRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRLRLL():
	U = QuantumCircuit(3, name="7LLRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRLRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRLRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLLRRR():
	U = QuantumCircuit(3, name="7LRLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLLRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLLRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLRLRR():
	U = QuantumCircuit(3, name="7RLLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLRLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLRLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRLLRR():
	U = QuantumCircuit(3, name="7RRRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRLLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRLLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRRRLL():
	U = QuantumCircuit(3, name="7RRRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRRRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRRRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLRLRL():
	U = QuantumCircuit(3, name="7RLLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLRLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLRLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRLLRL():
	U = QuantumCircuit(3, name="7RRRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRLLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRLLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRLRRL():
	U = QuantumCircuit(3, name="7RLRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRLRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRLRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRLRRR():
	U = QuantumCircuit(3, name="7RLRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRLRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRLRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLLRLR():
	U = QuantumCircuit(3, name="7RRLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLLRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLLRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRRRRR():
	U = QuantumCircuit(3, name="7RRRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRRRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRRRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRRRRL():
	U = QuantumCircuit(3, name="7RRRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRRRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRRRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLLLLL():
	U = QuantumCircuit(3, name="7LRLLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLLLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLLLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLLLLR():
	U = QuantumCircuit(3, name="7LRLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLLLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLLLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRLLLL():
	U = QuantumCircuit(3, name="7LRRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRLLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRLLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRLLLR():
	U = QuantumCircuit(3, name="7LRRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRLLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRLLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLLRLL():
	U = QuantumCircuit(3, name="7RRLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLLRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLLRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLLRLR():
	U = QuantumCircuit(3, name="7LLLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLLRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLLRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLLLLL():
	U = QuantumCircuit(3, name="7RRLLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLLLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLLLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLLLLR():
	U = QuantumCircuit(3, name="7RRLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLLLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLLLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLRRRR():
	U = QuantumCircuit(3, name="7RLLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLRRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLRRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLRRRL():
	U = QuantumCircuit(3, name="7RLLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLRRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLRRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRRLLR():
	U = QuantumCircuit(3, name="7RRRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRRLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRRLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLLRLL():
	U = QuantumCircuit(3, name="7LLLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLLRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLLRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRRLLL():
	U = QuantumCircuit(3, name="7RRRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRRLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRRLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLLRRL():
	U = QuantumCircuit(3, name="7RRLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLLRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLLRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLLRRR():
	U = QuantumCircuit(3, name="7RRLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLLRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLLRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRRLRL():
	U = QuantumCircuit(3, name="7RRRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRRLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRRLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLLRRL():
	U = QuantumCircuit(3, name="7LLLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLLRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLLRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLLRRR():
	U = QuantumCircuit(3, name="7LLLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLLRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLLRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRRLRR():
	U = QuantumCircuit(3, name="7RRRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRRLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRRLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRRLRR():
	U = QuantumCircuit(3, name="7LRRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRRLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRRLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRRLRL():
	U = QuantumCircuit(3, name="7LRRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRRLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRRLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLRRLR():
	U = QuantumCircuit(3, name="7RLLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLRRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLRRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRRLLL():
	U = QuantumCircuit(3, name="7LRRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRRLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRRLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLLLRL():
	U = QuantumCircuit(3, name="7RRLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLLLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLLLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLLLRR():
	U = QuantumCircuit(3, name="7RRLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLLLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLLLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRRLLR():
	U = QuantumCircuit(3, name="7LRRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRRLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRRLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLRRLR():
	U = QuantumCircuit(3, name="7RRLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLRRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLRRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLRRLL():
	U = QuantumCircuit(3, name="7RRLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLRRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLRRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLRLLR():
	U = QuantumCircuit(3, name="7RLLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLRLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLRLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLRLLL():
	U = QuantumCircuit(3, name="7RLLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLRLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLRLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLLRLL():
	U = QuantumCircuit(3, name="7LRLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLLRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLLRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLLLLL():
	U = QuantumCircuit(3, name="7LLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLLLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLLLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLLLLR():
	U = QuantumCircuit(3, name="7LLLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLLLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLLLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLLRLR():
	U = QuantumCircuit(3, name="7LRLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLLRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLLRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRRLLR():
	U = QuantumCircuit(3, name="7RLRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRRLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRRLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLLLRL():
	U = QuantumCircuit(3, name="7LLLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLLLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLLLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLLLRR():
	U = QuantumCircuit(3, name="7LLLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLLLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLLLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRRLRL():
	U = QuantumCircuit(3, name="7LLRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRRLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRRLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLRRLR():
	U = QuantumCircuit(3, name="7LLLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLRRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLRRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLRRLL():
	U = QuantumCircuit(3, name="7LLLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLRRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLRRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLLRRR():
	U = QuantumCircuit(3, name="7RLLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLLRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLLRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRRLRR():
	U = QuantumCircuit(3, name="7LLRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRRLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRRLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLRLRL():
	U = QuantumCircuit(3, name="7LRLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLRLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLRLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLRLRR():
	U = QuantumCircuit(3, name="7LRLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLRLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLRLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLLRRL():
	U = QuantumCircuit(3, name="7RLLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLLRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLLRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLRRRR():
	U = QuantumCircuit(3, name="7RRLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLRRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLRRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLRRRL():
	U = QuantumCircuit(3, name="7RRLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLRRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLRRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRRLLL():
	U = QuantumCircuit(3, name="7RLRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRRLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRRLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLRRRR():
	U = QuantumCircuit(3, name="7LLLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLRRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLRRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRRLLR():
	U = QuantumCircuit(3, name="7LLRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRRLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRRLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLRRRL():
	U = QuantumCircuit(3, name="7LLLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLRRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLRRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRRLLL():
	U = QuantumCircuit(3, name="7LLRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRRLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRRLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLRRLL():
	U = QuantumCircuit(3, name="7RLLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLRRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLRRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLLLRR():
	U = QuantumCircuit(3, name="7RLLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLLLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLLLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLLLRL():
	U = QuantumCircuit(3, name="7RLLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLLLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLLLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLRLRR():
	U = QuantumCircuit(3, name="7RRLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLRLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLRLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLRLRL():
	U = QuantumCircuit(3, name="7RRLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLRLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLRLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLLLLR():
	U = QuantumCircuit(3, name="7RLLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLLLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLLLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLRLLR():
	U = QuantumCircuit(3, name="7RRLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLRLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLRLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLRLLL():
	U = QuantumCircuit(3, name="7LLLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLRLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLRLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRLRLLL():
	U = QuantumCircuit(3, name="7RRLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRLRLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRLRLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRRLRL():
	U = QuantumCircuit(3, name="7RLRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRRLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRRLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLRLLR():
	U = QuantumCircuit(3, name="7LLLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLRLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLRLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRRLRR():
	U = QuantumCircuit(3, name="7RLRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRRLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRRLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRRRRR():
	U = QuantumCircuit(3, name="7LLRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRRRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRRRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRRRRL():
	U = QuantumCircuit(3, name="7LLRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRRRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRRRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLLLLL():
	U = QuantumCircuit(3, name="7RLLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLLLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLLLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRLRRL():
	U = QuantumCircuit(3, name="7LRRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRLRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRLRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRLRRR():
	U = QuantumCircuit(3, name="7LRRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRLRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRLRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLLLRR():
	U = QuantumCircuit(3, name="7LRLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLLLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLLLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLLLRL():
	U = QuantumCircuit(3, name="7LRLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLLLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLLLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLRRLL():
	U = QuantumCircuit(3, name="7LRLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLRRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLRRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLRRLR():
	U = QuantumCircuit(3, name="7LRLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLRRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLRRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRRRLR():
	U = QuantumCircuit(3, name="7LLRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRRRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRRRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRLLRL():
	U = QuantumCircuit(3, name="7RLRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRLLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRLLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRRRLL():
	U = QuantumCircuit(3, name="7LLRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRRRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRRRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRLLRR():
	U = QuantumCircuit(3, name="7LLRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRLLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRLLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRLLRL():
	U = QuantumCircuit(3, name="7LLRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRLLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRLLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRLRLR():
	U = QuantumCircuit(3, name="7LRRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRLRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRLRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRLLLL():
	U = QuantumCircuit(3, name="7RLRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRLLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRLLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRLRLL():
	U = QuantumCircuit(3, name="7RRRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRLRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRLRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRLRLR():
	U = QuantumCircuit(3, name="7RRRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRLRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRLRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRLLLR():
	U = QuantumCircuit(3, name="7RLRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRLLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRLLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLRLRL():
	U = QuantumCircuit(3, name="7LLLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLRLRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLRLRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLRRRL():
	U = QuantumCircuit(3, name="7LRLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLRRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLRRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLRRRR():
	U = QuantumCircuit(3, name="7LRLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLRRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLRRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LLLRLRR():
	U = QuantumCircuit(3, name="7LLLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLLRLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLLRLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRLRRR():
	U = QuantumCircuit(3, name="7RRRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRLRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRLRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLLRLR():
	U = QuantumCircuit(3, name="7RLLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLLRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLLRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLLLRLL():
	U = QuantumCircuit(3, name="7RLLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLLLRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLLLRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRLLLR():
	U = QuantumCircuit(3, name="7LLRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRLLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRLLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRRRRL():
	U = QuantumCircuit(3, name="7RLRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRRRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRRRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRRRRR():
	U = QuantumCircuit(3, name="7RLRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRRRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRRRRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRRLRLL():
	U = QuantumCircuit(3, name="7LRRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRRLRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRRLRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRLLLL():
	U = QuantumCircuit(3, name="7LLRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRLLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRLLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRLRRL():
	U = QuantumCircuit(3, name="7RRRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRLRRLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRLRRLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRRRLR():
	U = QuantumCircuit(3, name="7RLRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRRRLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRRRLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRRRLL():
	U = QuantumCircuit(3, name="7RLRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRRRLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRRRLLR().control(1), [0,1,2])
	return U.to_gate()

def get7RLRLLRR():
	U = QuantumCircuit(3, name="7RLRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RLRLLRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RLRLLRRR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLRLLL():
	U = QuantumCircuit(3, name="7LRLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLRLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLRLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LRLRLLR():
	U = QuantumCircuit(3, name="7LRLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LRLRLLRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LRLRLLRR().control(1), [0,1,2])
	return U.to_gate()

def get7RRRLLLL():
	U = QuantumCircuit(3, name="7RRRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8RRRLLLLL().control(1), [0,1,2])
	U.x(0)
	U.append(get8RRRLLLLR().control(1), [0,1,2])
	return U.to_gate()

def get7LLRLRRR():
	U = QuantumCircuit(3, name="7LLRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get8LLRLRRRL().control(1), [0,1,2])
	U.x(0)
	U.append(get8LLRLRRRR().control(1), [0,1,2])
	return U.to_gate()

def get6RLLRRR():
	U = QuantumCircuit(4, name="6RLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLLRRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLLRRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLLRRL():
	U = QuantumCircuit(4, name="6RLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLLRRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLLRRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRLLLL():
	U = QuantumCircuit(4, name="6LRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRLLLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRLLLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRLLLR():
	U = QuantumCircuit(4, name="6LRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRLLLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRLLLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRRRRL():
	U = QuantumCircuit(4, name="6RRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRRRRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRRRRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRRRRR():
	U = QuantumCircuit(4, name="6RRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRRRRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRRRRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLLLLR():
	U = QuantumCircuit(4, name="6RLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLLLLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLLLLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLLLLL():
	U = QuantumCircuit(4, name="6RLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLLLLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLLLLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRLLRL():
	U = QuantumCircuit(4, name="6LRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRLLRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRLLRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRRRLL():
	U = QuantumCircuit(4, name="6LRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRRRLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRRRLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRLLRR():
	U = QuantumCircuit(4, name="6LRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRLLRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRLLRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRRLRR():
	U = QuantumCircuit(4, name="6RRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRRLRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRRLRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRRLRL():
	U = QuantumCircuit(4, name="6RRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRRLRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRRLRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLLRLR():
	U = QuantumCircuit(4, name="6RLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLLRLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLLRLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLLRLL():
	U = QuantumCircuit(4, name="6RLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLLRLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLLRLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRLRRL():
	U = QuantumCircuit(4, name="6LRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRLRRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRLRRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRLRRR():
	U = QuantumCircuit(4, name="6LRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRLRRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRLRRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRRLLL():
	U = QuantumCircuit(4, name="6RRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRRLLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRRLLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRRLLR():
	U = QuantumCircuit(4, name="6RRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRRLLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRRLLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLLRRR():
	U = QuantumCircuit(4, name="6LLLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLLRRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLLRRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLLRRL():
	U = QuantumCircuit(4, name="6LLLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLLRRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLLRRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRLLLR():
	U = QuantumCircuit(4, name="6RRLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRLLLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRLLLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRLLLL():
	U = QuantumCircuit(4, name="6RRLLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRLLLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRLLLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRRLLL():
	U = QuantumCircuit(4, name="6LRRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRRLLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRRLLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRRLLR():
	U = QuantumCircuit(4, name="6LRRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRRLLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRRLLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRLRRR():
	U = QuantumCircuit(4, name="6RRLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRLRRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRLRRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRLRRL():
	U = QuantumCircuit(4, name="6RRLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRLRRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRLRRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRRRLR():
	U = QuantumCircuit(4, name="6LRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRRRLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRRRLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRRRLR():
	U = QuantumCircuit(4, name="6RRRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRRRLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRRRLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRLLRL():
	U = QuantumCircuit(4, name="6RRLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRLLRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRLLRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRLLRR():
	U = QuantumCircuit(4, name="6RRLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRLLRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRLLRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRRRLL():
	U = QuantumCircuit(4, name="6RRRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRRRLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRRRLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRRRRL():
	U = QuantumCircuit(4, name="6LRRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRRRRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRRRRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRRRRR():
	U = QuantumCircuit(4, name="6LRRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRRRRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRRRRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLLRLR():
	U = QuantumCircuit(4, name="6LLLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLLRLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLLRLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLLRLL():
	U = QuantumCircuit(4, name="6LLLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLLRLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLLRLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLRRRL():
	U = QuantumCircuit(4, name="6LLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLRRRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLRRRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLRRRR():
	U = QuantumCircuit(4, name="6LLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLRRRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLRRRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLRLLL():
	U = QuantumCircuit(4, name="6RLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLRLLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLRLLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLRLLR():
	U = QuantumCircuit(4, name="6RLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLRLLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLRLLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRRLRR():
	U = QuantumCircuit(4, name="6LRRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRRLRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRRLRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRRLRL():
	U = QuantumCircuit(4, name="6LRRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRRLRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRRLRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLLLLR():
	U = QuantumCircuit(4, name="6LLLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLLLLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLLLLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRLRLR():
	U = QuantumCircuit(4, name="6RRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRLRLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRLRLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLLLLL():
	U = QuantumCircuit(4, name="6LLLLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLLLLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLLLLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLRRLR():
	U = QuantumCircuit(4, name="6LLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLRRLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLRRLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLLLRR():
	U = QuantumCircuit(4, name="6LLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLLLRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLLLRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLLLRL():
	U = QuantumCircuit(4, name="6LLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLLLRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLLLRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLRRLL():
	U = QuantumCircuit(4, name="6LLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLRRLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLRRLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RRLRLL():
	U = QuantumCircuit(4, name="6RRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RRLRLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RRLRLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLRLRR():
	U = QuantumCircuit(4, name="6RLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLRLRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLRLRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLRLRL():
	U = QuantumCircuit(4, name="6RLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLRLRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLRLRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLRLRL():
	U = QuantumCircuit(4, name="6LLRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLRLRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLRLRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLRRRL():
	U = QuantumCircuit(4, name="6RLRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLRRRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLRRRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLRLRR():
	U = QuantumCircuit(4, name="6LLRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLRLRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLRLRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLRRRR():
	U = QuantumCircuit(4, name="6RLRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLRRRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLRRRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRLRLL():
	U = QuantumCircuit(4, name="6LRLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRLRLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRLRLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LRLRLR():
	U = QuantumCircuit(4, name="6LRLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LRLRLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LRLRLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLRLLL():
	U = QuantumCircuit(4, name="6LLRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLRLLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLRLLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6LLRLLR():
	U = QuantumCircuit(4, name="6LLRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7LLRLLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7LLRLLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLLLRL():
	U = QuantumCircuit(4, name="6RLLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLLLRLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLLLRLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLRRLR():
	U = QuantumCircuit(4, name="6RLRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLRRLRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLRRLRR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLRRLL():
	U = QuantumCircuit(4, name="6RLRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLRRLLL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLRRLLR().control(1), [0,1,2,3])
	return U.to_gate()

def get6RLLLRR():
	U = QuantumCircuit(4, name="6RLLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get7RLLLRRL().control(1), [0,1,2,3])
	U.x(0)
	U.append(get7RLLLRRR().control(1), [0,1,2,3])
	return U.to_gate()

def get5LRLRR():
	U = QuantumCircuit(5, name="5LRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LRLRRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LRLRRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LRLRL():
	U = QuantumCircuit(5, name="5LRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LRLRLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LRLRLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RLRLL():
	U = QuantumCircuit(5, name="5RLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RLRLLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RLRLLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RLRLR():
	U = QuantumCircuit(5, name="5RLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RLRLRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RLRLRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LRLLL():
	U = QuantumCircuit(5, name="5LRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LRLLLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LRLLLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LRLLR():
	U = QuantumCircuit(5, name="5LRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LRLLRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LRLLRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RLRRR():
	U = QuantumCircuit(5, name="5RLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RLRRRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RLRRRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RLRRL():
	U = QuantumCircuit(5, name="5RLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RLRRLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RLRRLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RLLRL():
	U = QuantumCircuit(5, name="5RLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RLLRLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RLLRLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RRRLL():
	U = QuantumCircuit(5, name="5RRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RRRLLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RRRLLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RLLRR():
	U = QuantumCircuit(5, name="5RLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RLLRRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RLLRRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RLLLR():
	U = QuantumCircuit(5, name="5RLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RLLLRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RLLLRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RLLLL():
	U = QuantumCircuit(5, name="5RLLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get6RLLLLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RLLLLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LLRRR():
	U = QuantumCircuit(5, name="5LLRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LLRRRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LLRRRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LLRRL():
	U = QuantumCircuit(5, name="5LLRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LLRRLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LLRRLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RRRRL():
	U = QuantumCircuit(5, name="5RRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RRRRLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RRRRLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RRRRR():
	U = QuantumCircuit(5, name="5RRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RRRRRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RRRRRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RRRLR():
	U = QuantumCircuit(5, name="5RRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RRRLRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RRRLRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LLRLL():
	U = QuantumCircuit(5, name="5LLRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LLRLLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LLRLLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RRLLL():
	U = QuantumCircuit(5, name="5RRLLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RRLLLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RRLLLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RRLLR():
	U = QuantumCircuit(5, name="5RRLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RRLLRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RRLLRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LLRLR():
	U = QuantumCircuit(5, name="5LLRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LLRLRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LLRLRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LRRRL():
	U = QuantumCircuit(5, name="5LRRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LRRRLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LRRRLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LRRRR():
	U = QuantumCircuit(5, name="5LRRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LRRRRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LRRRRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RRLRR():
	U = QuantumCircuit(5, name="5RRLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RRLRRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RRLRRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5RRLRL():
	U = QuantumCircuit(5, name="5RRLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6RRLRLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6RRLRLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LLLLR():
	U = QuantumCircuit(5, name="5LLLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LLLLRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LLLLRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LLLLL():
	U = QuantumCircuit(5, name="5LLLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get6LLLLLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LLLLLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LRRLR():
	U = QuantumCircuit(5, name="5LRRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LRRLRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LRRLRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LLLRR():
	U = QuantumCircuit(5, name="5LLLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LLLRRL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LLLRRR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LLLRL():
	U = QuantumCircuit(5, name="5LLLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LLLRLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LLLRLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get5LRRLL():
	U = QuantumCircuit(5, name="5LRRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get6LRRLLL().control(1), [0,1,2,3,4])
	U.x(0)
	U.append(get6LRRLLR().control(1), [0,1,2,3,4])
	return U.to_gate()

def get4RLRR():
	U = QuantumCircuit(6, name="4RLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5RLRRL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5RLRRR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4RLRL():
	U = QuantumCircuit(6, name="4RLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5RLRLL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5RLRLR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4LRLR():
	U = QuantumCircuit(6, name="4LRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5LRLRL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5LRLRR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4LRLL():
	U = QuantumCircuit(6, name="4LRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5LRLLL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5LRLLR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4LRRR():
	U = QuantumCircuit(6, name="4LRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5LRRRL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5LRRRR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4LRRL():
	U = QuantumCircuit(6, name="4LRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5LRRLL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5LRRLR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4RRLR():
	U = QuantumCircuit(6, name="4RRLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5RRLRL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5RRLRR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4RRLL():
	U = QuantumCircuit(6, name="4RRLL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5RRLLL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5RRLLR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4LLRR():
	U = QuantumCircuit(6, name="4LLRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5LLRRL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5LLRRR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4LLRL():
	U = QuantumCircuit(6, name="4LLRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5LLRLL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5LLRLR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4LLLR():
	U = QuantumCircuit(6, name="4LLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5LLLRL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5LLLRR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4LLLL():
	U = QuantumCircuit(6, name="4LLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get5LLLLL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5LLLLR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4RRRR():
	U = QuantumCircuit(6, name="4RRRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5RRRRL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5RRRRR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4RRRL():
	U = QuantumCircuit(6, name="4RRRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5RRRLL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5RRRLR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4RLLR():
	U = QuantumCircuit(6, name="4RLLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get5RLLRL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5RLLRR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get4RLLL():
	U = QuantumCircuit(6, name="4RLLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get5RLLLL().control(1), [0,1,2,3,4,5])
	U.x(0)
	U.append(get5RLLLR().control(1), [0,1,2,3,4,5])
	return U.to_gate()

def get3LRL():
	U = QuantumCircuit(7, name="3LRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get4LRLL().control(1), [0,1,2,3,4,5,6])
	U.x(0)
	U.append(get4LRLR().control(1), [0,1,2,3,4,5,6])
	return U.to_gate()

def get3LRR():
	U = QuantumCircuit(7, name="3LRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get4LRRL().control(1), [0,1,2,3,4,5,6])
	U.x(0)
	U.append(get4LRRR().control(1), [0,1,2,3,4,5,6])
	return U.to_gate()

def get3LLR():
	U = QuantumCircuit(7, name="3LLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get4LLRL().control(1), [0,1,2,3,4,5,6])
	U.x(0)
	U.append(get4LLRR().control(1), [0,1,2,3,4,5,6])
	return U.to_gate()

def get3LLL():
	U = QuantumCircuit(7, name="3LLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get4LLLL().control(1), [0,1,2,3,4,5,6])
	U.x(0)
	U.append(get4LLLR().control(1), [0,1,2,3,4,5,6])
	return U.to_gate()

def get3RRR():
	U = QuantumCircuit(7, name="3RRR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get4RRRL().control(1), [0,1,2,3,4,5,6])
	U.x(0)
	U.append(get4RRRR().control(1), [0,1,2,3,4,5,6])
	return U.to_gate()

def get3RRL():
	U = QuantumCircuit(7, name="3RRL")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get4RRLL().control(1), [0,1,2,3,4,5,6])
	U.x(0)
	U.append(get4RRLR().control(1), [0,1,2,3,4,5,6])
	return U.to_gate()

def get3RLR():
	U = QuantumCircuit(7, name="3RLR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get4RLRL().control(1), [0,1,2,3,4,5,6])
	U.x(0)
	U.append(get4RLRR().control(1), [0,1,2,3,4,5,6])
	return U.to_gate()

def get3RLL():
	U = QuantumCircuit(7, name="3RLL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get4RLLL().control(1), [0,1,2,3,4,5,6])
	U.x(0)
	U.append(get4RLLR().control(1), [0,1,2,3,4,5,6])
	return U.to_gate()

def get2RR():
	U = QuantumCircuit(8, name="2RR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get3RRL().control(1), [0,1,2,3,4,5,6,7])
	U.x(0)
	U.append(get3RRR().control(1), [0,1,2,3,4,5,6,7])
	return U.to_gate()

def get2RL():
	U = QuantumCircuit(8, name="2RL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get3RLL().control(1), [0,1,2,3,4,5,6,7])
	U.x(0)
	U.append(get3RLR().control(1), [0,1,2,3,4,5,6,7])
	return U.to_gate()

def get2LR():
	U = QuantumCircuit(8, name="2LR")
	U.ry(1.5707963705062866, 0)
	U.x(0)
	U.append(get3LRL().control(1), [0,1,2,3,4,5,6,7])
	U.x(0)
	U.append(get3LRR().control(1), [0,1,2,3,4,5,6,7])
	return U.to_gate()

def get2LL():
	U = QuantumCircuit(8, name="2LL")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get3LLL().control(1), [0,1,2,3,4,5,6,7])
	U.x(0)
	U.append(get3LLR().control(1), [0,1,2,3,4,5,6,7])
	return U.to_gate()

def get1R():
	U = QuantumCircuit(9, name="1R")
	U.ry(-0.3398369550704956, 0)
	U.x(0)
	U.append(get2RL().control(1), [0,1,2,3,4,5,6,7,8])
	U.x(0)
	U.append(get2RR().control(1), [0,1,2,3,4,5,6,7,8])
	return U.to_gate()

def get1L():
	U = QuantumCircuit(9, name="1L")
	U.ry(-1.5707963705062866, 0)
	U.x(0)
	U.append(get2LL().control(1), [0,1,2,3,4,5,6,7,8])
	U.x(0)
	U.append(get2LR().control(1), [0,1,2,3,4,5,6,7,8])
	return U.to_gate()

def get0():
	U = QuantumCircuit(10, name="0")
	U.ry(0.5235987901687622, 0)
	U.x(0)
	U.append(get1L().control(1), [0,1,2,3,4,5,6,7,8,9])
	U.x(0)
	U.append(get1R().control(1), [0,1,2,3,4,5,6,7,8,9])
	return U.to_gate()




for i in range(0, len(circuits)) :
	for j in range (0, qubits) :
		circuits[i].h(j)

circuits[0].append(get0(), [0,1,2,3,4,5,6,7,8,9])

for i in range(0, len(circuits)) :
	for j in range(0, qubits) :
		circuits[i].measure(j, qubits-j-1)

simulator = AerSimulator()
print("Backend name:", simulator.name)
start_time = time.time()
transpiled = transpile(circuits[0], simulator, optimization_level=2)
print("Transpilation time: %s seconds" % (time.time() - start_time))
start_time = time.time()
job = simulator.run(transpiled, shots=1024, memory=True)
print("Execution time: %s seconds" % (time.time() - start_time))
result = job.result()

counts = result.get_counts(circuits[0])

print("Counts:", counts)