# TCP Automata Simulator (FSM + Turing Machine)

A Theory of Computation project that models TCP connection behavior using both a Finite Automaton and a Turing Machine, with a unified test harness for validation.

---

## Overview

This project demonstrates how formal computational models can be applied to real-world networking systems. It simulates TCP connection behavior using:

- Finite Automaton (TCP State Machine)
- Turing Machine (Sequence Validator)
- Automated Test Harness

The system evaluates whether TCP event sequences are valid based on defined state transitions and formal language rules.

---

## Project Structure

tcp-fsm-turing-simulator/
│
├── tcp_fsm.py          # Finite Automaton TCP state model  
├── tcp_turing.py       # Turing Machine sequence validator  
├── test_all.py         # Combined test runner  
├── README.md           # Project documentation  

---

## Finite Automaton Model

The TCP connection lifecycle is modeled using the following states:

- CLOSED  
- SYN_SENT  
- SYN_RECEIVED  
- ESTABLISHED  
- FIN_WAIT_1  
- FIN_WAIT_2  
- TIME_WAIT  

### Input Events

- ACTIVE_OPEN  
- SYN_ACK  
- FIN  
- ACK  
- TIMEOUT  

The FSM transitions between states based on TCP events and rejects invalid transitions.

---

## Turing Machine Model

The Turing Machine validates encoded TCP event sequences.

### Symbol Encoding

- A = ACTIVE_OPEN  
- S = SYN_ACK  
- F = FIN  
- K = ACK  
- T = TIMEOUT  
- $ = End of input  

### Example Input

ASFKFT$

The machine processes symbols sequentially and accepts only valid TCP sequences.

---

## Test Harness

The `test_all.py` script runs multiple test cases across both models and compares results.

### Run All Tests

python test_all.py

This executes:
- TCP FSM simulation  
- Turing Machine validation  
- Pass/Fail comparison across multiple inputs  

---

## Running Individual Components

### Finite Automaton

python tcp_fsm.py

### Turing Machine

python tcp_turing.py ASFKFT$

---

## Example Output

### Valid Case

ASFKFT$
VALID TCP SEQUENCE

### Invalid Cases

AFKFT$  
SAFKFT$  
ASFFT$  
AST$  
ASFK$  

INVALID TCP SEQUENCE

---

## System Architecture

Input TCP Event Sequence  
        ↓  
Finite Automaton (TCP FSM)  
        ↓  
State Transition Evaluation  
        ↓  
Turing Machine Validator  
        ↓  
Acceptance / Rejection Decision  
        ↓  
Test Harness Verification  

---

## Key Concepts Demonstrated

- Finite Automata design and implementation  
- Turing Machine simulation  
- Formal language validation  
- State machine modeling of network protocols  
- Automated testing of computational systems  

---

## Technologies Used

- Python 3  
- Theory of Computation concepts  
- State machine design  
- CLI-based simulation  

---

## Author

Darold Kelly Jr.  
Cyber Operations (MSCS)  
Dakota State University  

---

## License

For educational and academic use only.
