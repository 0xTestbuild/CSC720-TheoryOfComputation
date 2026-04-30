import subprocess

# Test cases: (FSM events, TM tape, expected result)
test_cases = [
    (["ACTIVE_OPEN","SYN_ACK","FIN","ACK","FIN","TIMEOUT"], "ASFKFT$", "VALID"),
    (["ACTIVE_OPEN","FIN"], "AFKFT$", "INVALID"),
    (["SYN_ACK","ACTIVE_OPEN"], "SAFKFT$", "INVALID"),
    (["ACTIVE_OPEN","SYN_ACK","FIN","FIN"], "ASFFT$", "INVALID"),
    (["ACTIVE_OPEN","SYN_ACK","TIMEOUT"], "AST$", "INVALID"),
    (["ACTIVE_OPEN","SYN_ACK","FIN","ACK","FIN","TIMEOUT","ACTIVE_OPEN"], "ASFKFTA$", "INVALID"),
    ([], "$", "INVALID"),
    (["ACTIVE_OPEN","SYN_ACK","FIN","ACK"], "ASFK$", "INVALID"),
    (["ACTIVE_OPEN","SYN_ACK","FIN","ACK","TIMEOUT","FIN"], "ASFKTF$", "INVALID"),
]

def run_fsm(events):
    # Build inline Python command to run FSM
    cmd = [
        "python",
        "-c",
        (
            "from tcp_fsm import TCPStateMachine;"
            "tcp=TCPStateMachine();"
            f"tcp.run({events})"
        )
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout.strip()

def run_tm(tape):
    cmd = ["python", "tcp_turing.py", tape]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout.strip()

def evaluate_tm_output(output):
    if "VALID TCP SEQUENCE" in output:
        return "VALID"
    else:
        return "INVALID"

def main():
    print("=" * 60)
    print("RUNNING COMBINED TESTS FOR FSM AND TURING MACHINE")
    print("=" * 60)

    for i, (fsm_events, tm_tape, expected) in enumerate(test_cases, 1):
        print(f"\nTest Case {i}")
        print("-" * 60)

        print("FSM Input:", fsm_events)
        fsm_output = run_fsm(fsm_events)
        print("FSM Output:\n", fsm_output)

        print("\nTM Input:", tm_tape)
        tm_output = run_tm(tm_tape)
        print("TM Output:\n", tm_output)

        actual = evaluate_tm_output(tm_output)

        print("\nExpected:", expected)
        print("Actual:", actual)

        if actual == expected:
            print("RESULT: PASS")
        else:
            print("RESULT: FAIL")

    print("\n" + "=" * 60)
    print("TESTING COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    main()