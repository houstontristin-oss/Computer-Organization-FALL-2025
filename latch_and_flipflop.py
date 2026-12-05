"""
Tristin Houston

CS 2210 Computer Organization

Classes for SRLatchNor, SRLatchNand are given to you to serve as examples of
OOP with Python (JIC you haven't seen before).

Your task is to complete the DLatchNand and DFlipFlop classes, below, so
they pass all tests.
heehee
"""

class SRLatchNor:

    def __init__(self):
        self.q = 0  # initial state

    def receive_signal(self, s, r):
        if s and r:
            raise ValueError("Received prohibited input")
        if s and not r:
            # active-high SET
            self.q = 1
        elif not s and r:
            # active-high RESET
            self.q = 0
        else:
            # 0, 0; active-high no change
            pass

    def read(self):
        return self.q, int(not self.q)

    def __repr__(self):
        return f"<SRLatchNor Q={self.q} Q'={int(not self.q)}>"


class SRLatchNand:

    def __init__(self):
        self.q = 0  # initial state

    def receive_signal(self, s, r):
        if not s and not r:
            raise ValueError("Received prohibited input")
        elif s and not r:
            # active-low RESET
            self.q = 0
        elif not s and r:
            # active-low SET
            self.q = 1
        else:
            # 1, 1; active-low no change
            pass

    def read(self):
        return self.q, int(not self.q)

    def __repr__(self):
        return f"<SRLatchNand Q={self.q} Q'={int(not self.q)}>"


class DLatchNand:
    def __init__(self):
        self.q = 0  

    def receive_signal(self, enable, d):
        if enable == 0:
            pass
        else:
            self.q = d

    def read(self):
        return self.q, int(not self.q)

    def __repr__(self):
        return f"<DLatchNand Q={self.q} Q'={int(not self.q)}>"



class DFlipFlop:
    def __init__(self):
        self.q = 0
        self.first_latch = DLatchNand()
        self.second_latch = DLatchNand()

    def receive_signal(self, c, d):
        self.first_latch.receive_signal(int(not c), d)
        first_q, _ = self.first_latch.read()

        self.second_latch.receive_signal(c, first_q)
        self.q, _ = self.second_latch.read()

    def read(self):
        return self.q, int(not self.q)

    def __repr__(self):
        return f"<DFlipFlop Q={self.q} Q'={int(not self.q)}>"




if __name__ == '__main__':

    srl = SRLatchNor()
    print(srl)   # this just here to demonstrate __repr__

    srl.receive_signal(0, 1)
    q, nq = srl.read()
    assert q == 0
    assert nq == 1

    srl.receive_signal(0, 0)
    q, nq = srl.read()
    assert q == 0
    assert nq == 1

    srl.receive_signal(1, 0)
    q, nq = srl.read()
    assert q == 1
    assert nq == 0

    srl.receive_signal(0, 0)
    q, nq = srl.read()
    assert q == 1
    assert nq == 0

    print("All SRLatchNor tests passed!")

    dln = DLatchNand()   # starts in low state

    dln.receive_signal(0, 1)
    q, nq = dln.read()
    assert q == 0
    assert nq == 1

    dln.receive_signal(1, 1)
    q, nq = dln.read()
    assert q == 1
    assert nq == 0

    dln.receive_signal(1, 0)
    q, nq = dln.read()
    assert q == 0
    assert nq == 1

    print("All DLatchNand tests passed!")

    ff = DFlipFlop()

    ff.receive_signal(0, 1)
    ff.receive_signal(1, 1)
    assert ff.read()[0] == 1
    assert ff.read()[1] == 0

    ff.receive_signal(0, 0)
    ff.receive_signal(1, 0)
    assert ff.read()[0] == 0
    assert ff.read()[1] == 1

    print("All DFlipFlop tests passed!")
