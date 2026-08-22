import argparse
from calculator import add, divide, multiply, subtract

OPERATIONS = {'add': add, 'subtract': subtract, 'multiply': multiply, 'divide': divide}

def format_number(value):
    return str(int(value)) if value.is_integer() else str(value)

def main():
    parser = argparse.ArgumentParser(description='Simple Python calculator')
    parser.add_argument('operation', choices=OPERATIONS)
    parser.add_argument('first', type=float)
    parser.add_argument('second', type=float)
    args = parser.parse_args()
    try:
        result = OPERATIONS[args.operation](args.first, args.second)
    except ValueError as error:
        parser.error(str(error))
    print(f'Result: {format_number(result)}')

if __name__ == '__main__':
    main()
