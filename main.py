def mod_inv(n, p):
    return pow(n, p - 2, p)

def find(a, b, p):
    points = []
    for x in range(p):
        x_res = (x ** 3 + a * x + b) % p
        for y in range(p):
            y_res = (y ** 2) % p
            if y_res == x_res:
                points.append((x, y))
    return points

def is_on_curve(P, a, b, p):
    if P is None:
        return True
    x, y = P
    return (y**2 % p) == ((x**3 + a*x + b) % p)

def add(P, Q, a, p):
    if P is None:
        return Q
    if Q is None:
        return P
    if P == Q:
        return double(P, a, p)
    if P[0] == Q[0] and P[1] != Q[1]:
        return None

    lam = ((Q[1] - P[1]) * mod_inv(Q[0] - P[0], p)) % p
    print(f"  λ = (({Q[1]} - {P[1]}) * inv({Q[0]} - {P[0]}) mod {p} = {lam}")
    x_r = (lam ** 2 - P[0] - Q[0]) % p
    print(f"  x3 = λ² - x1 - x2 = {lam}² - {P[0]} - {Q[0]} mod {p} = {x_r}")
    y_r = (lam * (P[0] - x_r) - P[1]) % p
    print(f"  y3 = λ(x1 - x3) - y1 = {lam}({P[0]} - {x_r}) - {P[1]} mod {p} = {y_r}")
    return (x_r, y_r)

def double(P, a, p):
    if P is None:
        return None
    if P[1] == 0:
        return None

    lam = ((3 * P[0] ** 2 + a) * mod_inv(2 * P[1], p)) % p
    print(f"  λ = (3x1² + a) / (2y1) = (3*{P[0]}² + {a}) * inv(2*{P[1]}) mod {p} = {lam}")
    x_r = (lam ** 2 - 2 * P[0]) % p
    print(f"  x2 = λ² - 2x1 = {lam}² - 2*{P[0]} mod {p} = {x_r}")
    y_r = (lam * (P[0] - x_r) - P[1]) % p
    print(f"  y2 = λ(x1 - x2) - y1 = {lam}({P[0]} - {x_r}) - {P[1]} mod {p} = {y_r}")
    return (x_r, y_r)

def point_str(P):
    return "O" if P is None else str(P)

def multiply_numb(k, P, a, p):
    if k == 0:
        return None
    if k == 1:
        return P

    bits = bin(k)[2:]  # двоичное представление k без '0b'
    print(f"\nk = {k} в двоичной системе: {bits}")

    R = None  # O — бесконечно удалённая точка

    for i, bit in enumerate(bits):
        step = i + 1
        if bit == '1':
            # Удваиваем и складываем
            print(f"\nШаг {step}: бит = 1 → удваиваем и складываем")

            print(f"  R = 2R = 2 * {point_str(R)}")
            R = double(R, a, p)
            print(f"  R = {point_str(R)}")

            print(f"  R = R + P = {point_str(R)} + {point_str(P)}")
            R = add(R, P, a, p)
            print(f"  R = {point_str(R)}")
        else:
            # Только удваиваем
            print(f"\nШаг {step}: бит = 0 → только удваиваем")

            print(f"  R = 2R = 2 * {point_str(R)}")
            R = double(R, a, p)
            print(f"  R = {point_str(R)}")

    return R


a, b, p = map(int, input("Введите a, b, p: ").split())
print(f"y² ≡ x³ + {a}x + {b} (mod {p})")
points = find(a, b, p)
print("Все точки", points, 'и О')

while True:
    P_input = input("\nВведите координаты P (x y): ")
    if P_input.lower() == 'exit':
        exit()
    try:
        Px, Py = map(int, P_input.split())
        P = (Px, Py)
        if is_on_curve(P, a, b, p):
            break
        print("Точка P не принадлежит кривой")
    except:
        print("Некорректный ввод")

while True:
    k_input = input("Введите k: ")
    try:
        k = int(k_input)
        if k > 0:
            break
        print("Скаляр должен быть положительным числом.")
    except:
        print("Некорректный ввод")

result = multiply_numb(k, P, a, p)
print(f"\n{k}P = {point_str(result) if result is not None else 'O — бесконечно удалённая точка'}")