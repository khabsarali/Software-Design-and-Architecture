"""Check the five Lab 05 routes in the editable Draw.io models."""
from collections import Counter
from pathlib import Path
from xml.etree import ElementTree

LAB = Path(__file__).resolve().parents[1]


def verify(name, paths):
    model = ElementTree.parse(LAB / f"Lab05_{name}_2025-SE-31.drawio")
    cells = list(model.iter("mxCell"))
    vertices = {c.get("id") for c in cells if c.get("vertex") == "1"}
    actual = Counter((c.get("source"), c.get("value", ""), c.get("target"))
                     for c in cells if c.get("edge") == "1")
    expected = set()
    for path in paths:
        source = path[0]
        for step in path[1:]:
            guard, target = step if isinstance(step, tuple) else ("", step)
            if source not in vertices or target not in vertices:
                raise ValueError(f"Missing node on {source} -> {target}")
            expected.add((source, guard, target))
            source = target
    required = Counter(expected)
    if actual != required:
        raise ValueError(f"{name} missing {required - actual}, extra {actual - required}")
    print(f"{name} passed ({len(paths)} routes, {len(actual)} arrows)")


if __name__ == "__main__":
    login = ["initial", "act1", "act2", "dec1"]
    verify("Login_Practice", [
        login + [("[Yes]", "act3"), "final1"],
        login + [("[No]", "act4"), "final2"],
    ])
    cart = ["init", "a1", "a2", "a3", "a4", "d1"]
    payment = cart + [("[All items in stock]", "a5"), "a6", "d2"]
    verify("Online_Shopping", [
        cart + [("[One or more items unavailable]", "a_stock_fail"), "final_stock"],
        payment + [("[Payment failed]", "a_pay_fail"), "final_pay"],
        payment + [("[Payment succeeds]", "a7"), "a8", "final_success"],
    ])
