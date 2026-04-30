import sys

class TuringMachineTCP:
    def __init__(self, tape):
        self.tape = list(tape)
        self.head = 0
        self.state = "q0"

    def step(self):
        if self.head >= len(self.tape):
            self.state = "q_reject"
            return

        symbol = self.tape[self.head]

        # enforce end symbol correctness
        if symbol not in ["A", "S", "F", "K", "T", "$"]:
            self.state = "q_reject"
            return

        # transitions
        if self.state == "q0":
            if symbol == "A":
                self.state = "q1"
            else:
                self.state = "q_reject"

        elif self.state == "q1":
            if symbol == "S":
                self.state = "q2"
            else:
                self.state = "q_reject"

        elif self.state == "q2":
            if symbol == "F":
                self.state = "q3"
            else:
                self.state = "q_reject"

        elif self.state == "q3":
            if symbol == "K":
                self.state = "q4"
            else:
                self.state = "q_reject"

        elif self.state == "q4":
            if symbol == "F":
                self.state = "q5"
            else:
                self.state = "q_reject"

        elif self.state == "q5":
            if symbol == "T":
                self.state = "q6"
            else:
                self.state = "q_reject"

        elif self.state == "q6":
            if symbol == "$":
                self.state = "q_accept"
            else:
                self.state = "q_reject"

        # only advance if still valid
        if self.state not in ["q_reject", "q_accept"]:

            self.head += 1
def run(self):
    print("Initial Tape:", "".join(self.tape))

    while self.state not in ["q_accept", "q_reject"]:
        self.step()

    # IMPORTANT: ensure full tape was consumed properly
    if self.state == "q_accept" and self.head == len(self.tape):
        print("Result: VALID TCP SEQUENCE")
    else:
        print("Result: INVALID TCP SEQUENCE")


if __name__ == "__main__":
    tape_input = sys.argv[1] if len(sys.argv) > 1 else "ASFKFT$"
    tm = TuringMachineTCP(tape_input)
    tm.run()