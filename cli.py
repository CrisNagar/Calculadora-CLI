import sys
import argparse
from calc.core import add, sub, mul, div

FUNCS = { "add": add, "sub": sub, "mul": mul, "div": div }

def build_parser():
    parser = argparse.ArgumentParser(description="Calculator CLI")
    parser.add_argument("op", nargs="?", choices=list(FUNCS.keys()), help="Operation")
    parser.add_argument("a", type=float, help="First number")
    parser.add_argument("b", type=float, help="Second number")
    return parser

def run_args(op, a, b):
    try:
        print(FUNCS[op](a, b))
        return 0
    except ZeroDivisionError as e:
        print(f"Error: {e}")
        return 2
    except Exception as e:
        print(f"Error: {e}")
        return 1

def run_interactive():
    print("Calculator CLI (write 'exit' to finish)")
    while True:
        op = input("Operation: [add|sub|mul|div]: ").strip().lower()
        if op == "exit":
            break
        if op not in FUNCS:
            print("Invalid operation")
            continue

        try:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            res = FUNCS[op](a, b)
            print(f"Result: {res}")
        except ValueError:
            print("Invalid operation")
        except ZeroDivisionError as e:
            print(f"Error: {e}")

def main():
    parser = build_parser()
    if len(sys.argv) == 1:
        run_interactive()
        return

    args = parser.parse_args()
    if args.op is None or args.a is None or args.b is None:
        parser.error("Debes indicar op a b, o no indicar nada para modo interactivo.")
    rc = run_args(args.op, args.a, args.b)
    sys.exit(rc)

if __name__ == "__main__":
    main()

