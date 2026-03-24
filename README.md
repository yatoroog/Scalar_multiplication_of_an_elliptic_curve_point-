# Elliptic Curve Scalar Multiplication over GF(p)

Implementation of elliptic curve point arithmetic over a prime finite field, using the **double-and-add** algorithm for scalar multiplication.

**Course:** Methods of Algebraic Geometry in Cryptography — Lab 5

## Features

- Enumerate all points on the curve `y² ≡ x³ + ax + b (mod p)`
- Point addition and point doubling with step-by-step output
- Scalar multiplication `kP` via the binary (double-and-add) method
- Modular inverse via Fermat's little theorem

## Usage

```bash
python main.py
```

### Input

1. Curve parameters `a`, `b`, and prime `p` (space-separated)
2. Base point `P` coordinates `x y`
3. Scalar `k`

### Example

```
Введите a, b, p: 1 1 23
y² ≡ x³ + 1x + 1 (mod 23)
Все точки [(0, 1), (0, 22), (1, 7), (1, 16), ...] и О

Введите координаты P (x y): 0 1
Введите k: 5

k = 5 в двоичной системе: 101
...
5P = (7, 11)
```

## Requirements

- Python 3.x (no external dependencies)

---

# Скалярное умножение точки эллиптической кривой над GF(p)

Реализация арифметики точек эллиптической кривой над конечным простым полем с использованием алгоритма **удвоения и сложения** для скалярного умножения.

**Дисциплина:** Методы алгебраической геометрии в криптографии — Лабораторная работа 5

## Возможности

- Перечисление всех точек кривой `y² ≡ x³ + ax + b (mod p)`
- Сложение и удвоение точек с пошаговым выводом
- Скалярное умножение `kP` бинарным методом (удвоение и сложение)
- Модулярное обратное через малую теорему Ферма

## Запуск

```bash
python main.py
```

### Ввод

1. Параметры кривой `a`, `b` и простое число `p` (через пробел)
2. Координаты базовой точки `P` — `x y`
3. Скаляр `k`

### Пример

```
Введите a, b, p: 1 1 23
y² ≡ x³ + 1x + 1 (mod 23)
Все точки [(0, 1), (0, 22), (1, 7), (1, 16), ...] и О

Введите координаты P (x y): 0 1
Введите k: 5

k = 5 в двоичной системе: 101
...
5P = (7, 11)
```

## Требования

- Python 3.x (без внешних зависимостей)
