import math
from calc.core import add, sub, mul, div
import sys
import subprocess
import os
import pytest

PY = sys.executable
CLI = os.path.join(os.path.dirname(__file__), "..", "cli.py")

def run_cli(*args):
    result = subprocess.run([PY, CLI, *args], capture_output=True, text=True)
    return result.returncode, result.stdout.strip(), result.stderr.strip()

def test_cli_add_ok():
    code, out, err = run_cli("add", "2", "3")
    assert code == 0
    assert out == "5.0"

def test_cli_div_zero_exit_code():
    code, out, err = run_cli("div", "1", "0")
    assert code == 2
    assert "Error" in out

def test_cli_missing_args_errors():
    code, out, err = run_cli("add", "2")
    # argparse imprime en stderr y sale con código 2
    assert code == 2
    assert "error" in err.lower()

def test_add():
    assert add(2, 3) == 5

def test_sub():
    assert sub(5, 3) == 2

def test_mul():
    assert mul(2, 4) == 8

def test_div_normal():
    assert div(10, 2) == 5

def test_div_zero():
    with pytest.raises(ZeroDivisionError):
        div(10, 0)

def test_float_precision():
    assert math.isclose(add(0.1, 0.2), 0.3, rel_tol=1e-9, abs_tol=1e-12)
