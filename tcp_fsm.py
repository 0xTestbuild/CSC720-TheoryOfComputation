class TCPStateMachine:
    def __init__(self):
        self.state = "CLOSED"

        self.transitions = {
            ("CLOSED", "PASSIVE_OPEN"): "LISTEN",
            ("CLOSED", "ACTIVE_OPEN"): "SYN_SENT",

            ("LISTEN", "SYN"): "SYN_RECEIVED",
            ("LISTEN", "SEND"): "SYN_SENT",

            ("SYN_SENT", "SYN"): "SYN_RECEIVED",
            ("SYN_SENT", "SYN_ACK"): "ESTABLISHED",

            ("SYN_RECEIVED", "ACK"): "ESTABLISHED",

            ("ESTABLISHED", "FIN"): "FIN_WAIT_1",

            ("FIN_WAIT_1", "ACK"): "FIN_WAIT_2",
            ("FIN_WAIT_2", "FIN"): "TIME_WAIT",

            ("TIME_WAIT", "TIMEOUT"): "CLOSED",
        }

    def process(self, event):
        key = (self.state, event)

        if key in self.transitions:
            next_state = self.transitions[key]
            print(f"{self.state} --({event})--> {next_state}")
            self.state = next_state
        else:
            print(f"Invalid transition: {self.state} --({event})--> ?")

    def run(self, events):
        print(f"Starting State: {self.state}")
        for event in events:
            self.process(event)
        print(f"Final State: {self.state}")


if __name__ == "__main__":
    tcp = TCPStateMachine()

    events = [
        "ACTIVE_OPEN",
        "SYN_ACK",
        "FIN",
        "ACK",
        "FIN",
        "TIMEOUT"
    ]

    tcp.run(events)