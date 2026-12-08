"""A deliberately small safe calculator: no eval or arbitrary expression parsing."""
import argparse
import math
import operator

OPERATIONS = {'add': operator.add, 'subtract': operator.sub, 'multiply': operator.mul, 'divide': operator.truediv}


def calculate(operation, left, right):
    if operation not in OPERATIONS:
        raise ValueError('unsupported operation')
    if not all(math.isfinite(value) for value in (left, right)):
        raise ValueError('operands must be finite')
    if operation == 'divide' and right == 0:
        raise ValueError('cannot divide by zero')
    result = OPERATIONS[operation](left, right)
    if not math.isfinite(result):
        raise ValueError('result is not finite')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=OPERATIONS)
    parser.add_argument('left', type=float)
    parser.add_argument('right', type=float)
    args = parser.parse_args()
    try:
        result = calculate(args.operation, args.left, args.right)
    except ValueError as error:
        parser.error(str(error))
    print(result)


if __name__ == '__main__':
    main()
