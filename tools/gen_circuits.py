"""Generate the trackA-architecture Logisim circuits: learner skeletons (pins only) and reference solutions.

    python tools/gen_circuits.py ../MiloCyberCourse          # writes skeletons there + solutions here

Reference circuits are wired with Tunnels (named connections) instead of wires, so they can be
generated from a netlist. Port geometry (Logisim-evolution 5.x, default "medium" gates facing east):
the gate's location is its output; inputs sit dx pixels to the left, 20px above/below.
"""
from __future__ import annotations

import sys
from pathlib import Path
from xml.sax.saxutils import quoteattr

HERE = Path(__file__).resolve().parents[1]
C2 = "courses/trackA-architecture"

GATE_DX = {"AND": 50, "OR": 50, "NAND": 60, "NOR": 60, "XOR": 60, "XNOR": 70, "NOT": 30}

HEADER = """<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<project source="5.1.0" version="1.0">
  This file is intended to be loaded by Logisim-evolution v5.1.0 (https://github.com/logisim-evolution/).
  <lib desc="#Wiring" name="0"/>
  <lib desc="#Gates" name="1"/>
  <lib desc="#Base" name="2"/>
  <main name="main"/>
  <circuit name="main">
"""
FOOTER = """  </circuit>
</project>
"""


def comp(lib: str, x: int, y: int, name: str, **attrs) -> str:
    inner = "".join(f'<a name="{k}" val={quoteattr(str(v))}/>' for k, v in attrs.items())
    return f'    <comp lib="{lib}" loc="({x},{y})" name="{name}">{inner}</comp>\n'


def tunnel(x, y, net, facing="east"):
    return comp("0", x, y, "Tunnel", facing=facing, label=net)


class Circuit:
    def __init__(self, inputs, outputs, note):
        self.inputs = inputs      # [(name, width)]
        self.outputs = outputs
        self.note = note
        self.gates = []           # [(kind, out_net, [in_nets])]

    def gate(self, kind, out, *ins):
        self.gates.append((kind, out, list(ins)))
        return out

    # ---- rendering ----
    def _pins(self, wired: bool) -> str:
        xml = comp("2", 300, 40, "Text", text=self.note)
        for i, (name, width) in enumerate(self.inputs):
            y = 100 + i * 60
            xml += comp("0", 100, y, "Pin", appearance="NewPins", label=name, width=width)
            if wired:
                xml += self._bus(100, y, name, width, facing="west")
        right = 300 + 160 * (len(self.gates) // 6 + 1) if wired else 500
        for i, (name, width) in enumerate(self.outputs):
            y = 100 + i * 60
            xml += comp("0", right, y, "Pin", appearance="NewPins", facing="west", label=name, type="output", width=width)
            if wired:
                xml += self._bus(right, y, name, width, facing="east")
        return xml

    @staticmethod
    def _bus(x, y, name, width, facing):
        if width == 1:
            return tunnel(x, y, name, facing)
        # splitter: combined end at (x,y), bit k at (x+20, y-40+10k) (fanout 4 layout)
        xml = comp("0", x, y, "Splitter", fanout=width, incoming=width)
        for k in range(width):
            xml += tunnel(x + 20, y - 10 * width + 10 * k, f"{name}{k}", "west")
        return xml

    def render(self, wired: bool) -> str:
        xml = self._pins(wired)
        if wired:
            for i, (kind, out, ins) in enumerate(self.gates):
                gx, gy = 300 + (i // 6) * 160, 100 + (i % 6) * 90
                xml += comp("1", gx, gy, f"{kind} Gate")
                xml += tunnel(gx, gy, out, "west")
                dx = GATE_DX[kind]
                ys = [gy] if kind == "NOT" else [gy - 20, gy + 20]
                for net, iy in zip(ins, ys):
                    xml += tunnel(gx - dx, iy, net, "east")
        skeleton_note = "" if wired else "  <!-- FILLMEIN: build the circuit, then File > Save -->\n"
        return HEADER + xml + skeleton_note + FOOTER


def gates_builtin():
    c = Circuit([("A", 1), ("B", 1)], [("AND", 1), ("OR", 1), ("NOT_A", 1), ("XOR", 1), ("NOR", 1), ("NAND", 1)],
                "2a: connect A and B to each output through the matching built-in gate")
    c.gate("AND", "AND", "A", "B")
    c.gate("OR", "OR", "A", "B")
    c.gate("NOT", "NOT_A", "A")
    c.gate("XOR", "XOR", "A", "B")
    c.gate("NOR", "NOR", "A", "B")
    c.gate("NAND", "NAND", "A", "B")
    return c


def nand_only():
    c = Circuit([("A", 1), ("B", 1)], [("NOT_A", 1), ("AND", 1), ("OR", 1), ("NOR", 1), ("XOR", 1)],
                "2b: same outputs again, but you may ONLY use NAND gates")
    c.gate("NAND", "NOT_A", "A", "A")
    c.gate("NAND", "nb", "B", "B")
    c.gate("NAND", "ab", "A", "B")
    c.gate("NAND", "AND", "ab", "ab")
    c.gate("NAND", "OR", "NOT_A", "nb")
    c.gate("NAND", "NOR", "OR", "OR")
    c.gate("NAND", "x1", "A", "ab")
    c.gate("NAND", "x2", "B", "ab")
    c.gate("NAND", "XOR", "x1", "x2")
    return c


def half_adder():
    c = Circuit([("A", 1), ("B", 1)], [("S", 1), ("C", 1)], "2c: half adder. S = sum bit, C = carry bit")
    c.gate("XOR", "S", "A", "B")
    c.gate("AND", "C", "A", "B")
    return c


def full_adder():
    c = Circuit([("A", 1), ("B", 1), ("Cin", 1)], [("S", 1), ("Cout", 1)],
                "2d: full adder. Hint: two half adders and an OR gate")
    c.gate("XOR", "p", "A", "B")
    c.gate("XOR", "S", "p", "Cin")
    c.gate("AND", "g", "A", "B")
    c.gate("AND", "pc", "p", "Cin")
    c.gate("OR", "Cout", "g", "pc")
    return c


def adder4():
    c = Circuit([("A", 4), ("B", 4), ("Cin", 1)], [("S", 4), ("Cout", 1)],
                "2e: 4-bit ripple-carry adder. Splitters turn a 4-bit wire into 4 single wires")
    carry = "Cin"
    for k in range(4):
        a, b = f"A{k}", f"B{k}"
        c.gate("XOR", f"p{k}", a, b)
        c.gate("XOR", f"S{k}", f"p{k}", carry)
        c.gate("AND", f"g{k}", a, b)
        c.gate("AND", f"pc{k}", f"p{k}", carry)
        nxt = "Cout" if k == 3 else f"c{k + 1}"
        c.gate("OR", nxt, f"g{k}", f"pc{k}")
        carry = nxt
    return c


def select():
    c = Circuit([("A", 1), ("B", 1), ("S", 1)], [("OUT", 1)], "A2m, version A: when S is 0, OUT is A. When S is 1, OUT is B")
    c.gate("NOT", "ns", "S")
    c.gate("AND", "x", "A", "ns")
    c.gate("AND", "y", "B", "S")
    c.gate("OR", "OUT", "x", "y")
    return c


def alarm():
    c = Circuit([("ARMED", 1), ("DOOR", 1), ("PANIC", 1)], [("ALARM", 1)],
                "A2m, version B: when ARMED is 1, ALARM is DOOR. When ARMED is 0, ALARM is PANIC")
    c.gate("NOT", "off", "ARMED")
    c.gate("AND", "x", "DOOR", "ARMED")
    c.gate("AND", "y", "PANIC", "off")
    c.gate("OR", "ALARM", "x", "y")
    return c


CIRCUITS = {
    "2a_gates/gates.circ": gates_builtin,
    "2b_nand_only/nand_only.circ": nand_only,
    "2c_half_adder/half_adder.circ": half_adder,
    "2d_full_adder/full_adder.circ": full_adder,
    "2e_adder4/adder4.circ": adder4,
    "2m_assessment/a1_select.circ": select,
    "2m_assessment/b1_alarm.circ": alarm,
}


def main():
    course_repo = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
    for rel, build in CIRCUITS.items():
        circuit = build()
        out = HERE / C2 / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(circuit.render(wired=True), encoding="utf-8")
        if course_repo:
            skel = course_repo / C2 / rel
            skel.parent.mkdir(parents=True, exist_ok=True)
            skel.write_text(circuit.render(wired=False), encoding="utf-8")
        print("wrote", rel)


if __name__ == "__main__":
    main()
