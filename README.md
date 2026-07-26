# Half Adder (Python)

## Overview
This project implements a Half Adder using Python. A Half Adder is a basic digital logic circuit that adds two single-bit binary numbers and produces a Sum and Carry output.

## Features
- Computes Sum using XOR
- Computes Carry using AND
- Displays the complete truth table
- Includes automated unit tests
- Simple and beginner-friendly implementation

## Project Structure

```text
Half-Adder/
│── README.md
│── LICENSE
│── requirements.txt
│── half_adder.py
│── truth_table.txt
│── tests/
│   └── test_half_adder.py
│── .gitignore
```

## Logic

- Sum = A XOR B
- Carry = A AND B

## Example Output

```text
Half Adder Truth Table
----------------------
A B | Sum Carry
0 0 | 0    0
0 1 | 1    0
1 0 | 1    0
1 1 | 0    1
```

## Requirements

- Python 3.x

## How to Run

```bash
python half_adder.py
```

## Run Tests

```bash
python -m unittest tests/test_half_adder.py
```

## Author

Syeda Samia Qurratulain

## License

MIT License