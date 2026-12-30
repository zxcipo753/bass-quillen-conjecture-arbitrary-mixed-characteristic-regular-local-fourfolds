#!/usr/bin/env python3
"""Exact checks for the Bass-Quillen paper on mixed characteristic (0, p), p >= 5.

The geometric, K-theoretic and homotopy arguments are mathematical arguments.
This program does not decide freeness and does not construct the field lift.
Only the Python standard library is used. Run python3 -I -B verify.py.
"""
from fractions import Fraction
from itertools import product
from math import factorial, gcd


def require(value, label):
    if not value:
        raise ArithmeticError(label)


class Poly:
    """Sparse Z-polynomials. A monomial is a sorted tuple of variable names."""
    def __init__(self, x):
        if isinstance(x, dict):
            self.d = {m: c for m, c in x.items() if c}
        elif isinstance(x, str):
            self.d = {(x,): 1}
        else:
            self.d = {(): x} if x else {}

    def __add__(self, rhs):
        out = self.d.copy()
        for m, c in pol(rhs).d.items():
            out[m] = out.get(m, 0) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.d.items()})

    def __sub__(self, rhs):
        return self + (-rhs)

    def __rsub__(self, lhs):
        return lhs + (-self)

    def __mul__(self, rhs):
        out = {}
        for m, a in self.d.items():
            for n, b in pol(rhs).d.items():
                u = tuple(sorted(m + n))
                out[u] = out.get(u, 0) + a*b
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        require(n >= 0, "negative exponent")
        r = Poly(1)
        for _ in range(n):
            r *= self
        return r

    def __eq__(self, rhs):
        return self.d == pol(rhs).d

    def __repr__(self):
        return repr(self.d)


def pol(x):
    return x if isinstance(x, Poly) else Poly(x)


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def zero(n, m):
    return [[0 for _ in range(m)] for _ in range(n)]


def tr(a):
    return [list(row) for row in zip(*a)]


def mul(a, b):
    require(len(a[0]) == len(b), "matrix dimensions")
    return [[sum(x*y for x, y in zip(row, col)) for col in tr(b)] for row in a]


def add(a, b):
    require(len(a) == len(b) and len(a[0]) == len(b[0]), "sum dimensions")
    return [[x+y for x, y in zip(row, other)] for row, other in zip(a, b)]


def scale(f, a):
    return [[f*x for x in r] for r in a]


def block(a, b, c, d):
    return [x+y for x, y in zip(a, b)] + [x+y for x, y in zip(c, d)]


def det2(a):
    return a[0][0]*a[1][1] - a[0][1]*a[1][0]


def adj2(a):
    return [[a[1][1], -a[0][1]], [-a[1][0], a[0][0]]]


def shears():
    j = [[0, 1], [-1, 0]]
    psi = zero(4, 4)
    for a in range(4):
        for b in range(a+1, 4):
            psi[a][b] = Poly("p%d%d" % (a, b))
            psi[b][a] = -psi[a][b]
    big = block(j, zero(2, 4), zero(4, 2), psi)
    v = [[Poly("v%d" % a)] for a in range(4)]
    row = mul(tr(v), psi)
    ell = Poly("lambda")
    upper = block([[1, ell], [0, 1]], row+zero(1, 4),
                  [[0, x] for x, in v], eye(4))
    lower = block([[1, 0], [ell, 1]], zero(1, 4)+scale(-1, row),
                  [[x, 0] for x, in v], eye(4))
    for s in (upper, lower):
        require(mul(mul(tr(s), big), s) == big, "plane shear")
    # Pointed homotopy in the degree calculation.
    t = Poly("t")
    path = [[1-t, t], [-1+(1-2*t)*(1-t), 1+(1-2*t)*t]]
    require(det2(path) == 1, "base point path")
    for i, target in [(0, eye(2)), (1, j)]:
        require([[1-i, i], [-1+(1-2*i)*(1-i), 1+(1-2*i)*i]] == target, "path endpoint")
    print("ok  Plane shears in six coordinates and the pointed degree path")


def alternating():
    b, f, g, z, x, y = map(Poly, "bfgzxy")
    u = [[f, g], [-y, x]]
    j = [[0, 1], [-1, 0]]
    m = [[0, b, f, g], [-b, 0, y, -x], [-f, -y, 0, z], [-g, x, -z, 0]]
    pf = m[0][1]*m[2][3]-m[0][2]*m[1][3]+m[0][3]*m[1][2]
    require(pf == b*z + det2(u), "Pfaffian of the triple")
    sign = eye(4)
    sign[1][1] = -1
    swap = eye(4)[2:] + eye(4)[:2]
    turn = block(eye(2), zero(2, 2), zero(2, 2), j)
    transformed = mul(mul(turn, mul(mul(sign, m), sign)), mul(swap, turn))
    require(transformed == block(u, scale(b, eye(2)), scale(-z, eye(2)), adj2(u)),
            "transfer with its signs")
    require(add(mul(adj2(u), u), scale(b*z, eye(2))) == scale(pf, eye(2)),
            "transfer lower left block times the divisor")
    # Change both lifts independently without using any division.
    p = [[Poly("p%d%d" % (i, k)) for k in range(2)] for i in range(2)]
    q = [[Poly("q%d%d" % (i, k)) for k in range(2)] for i in range(2)]
    elem_p = block(eye(2), zero(2, 2), p, eye(2))
    elem_q = block(eye(2), zero(2, 2), q, eye(2))
    new = mul(mul(elem_q, transformed), elem_p)
    ll = add(scale(-z, eye(2)), add(mul(adj2(u), p), mul(q, add(u, scale(b, p)))))
    require(new == block(add(u, scale(b, p)), scale(b, eye(2)), ll,
                         add(adj2(u), scale(b, q))), "change of lifts")
    a = [[Poly("U%d%d" % (i, k)) for k in range(3)] for i in range(3)]
    ki = block(zero(3, 3), scale(-1, eye(3)), eye(3), zero(3, 3))
    t = Poly("t")
    for d in (2, 3, 7):
        l = [r+s for r, s in zip(scale(t, eye(3)), scale(t**(d-1), a))]
        require(mul(mul(l, ki), tr(l)) == scale(t**d, add(a, scale(-1, tr(a)))),
                "Schur coefficient")
    print("ok  Triple Pfaffian, transfer, arbitrary lift changes and three Schur identities")


def times_series(a, b):
    return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(len(a))]


def power_series(a, n):
    out = [1]+[0]*(len(a)-1)
    while n:
        if n % 2:
            out = times_series(out, a)
        a = times_series(a, a)
        n //= 2
    return out


def powers():
    # Binomial recurrence over Q, truncated before X^13.
    for k in (2, 3, 6, 8, 12, 24):
        q = [Fraction(1)]
        for j in range(1, 13):
            q.append(q[-1]*(Fraction(1, k)-j+1)/j)
        require(power_series(q, k) == [1, 1]+[0]*11, "nilpotent root")
        for a in q:
            d = a.denominator
            while gcd(d, k) > 1:
                d //= gcd(d, k)
            require(d == 1, "root denominators")
    z = Poly("z")
    for k in (1, 2, 3, 6, 8, 12, 24):
        require(z**k + (1-z)*sum(z**i for i in range(k)) == 1, "powered dual")
    require(2*factorial(3) == 12 and 2*12 == factorial(4) == 24, "ranks")
    # The first coefficient already obstructs both root series.
    for p in (2, 3):
        for k in (12, 24):
            require(all((k*a-1) % p != 0 for a in range(p)), "linear coefficient")
    # A self-adjoint pencil of index three in split order. Clear the factor 8.
    t = Poly("T")
    c = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    n = block(c, zero(3, 3), zero(3, 3), tr(c))
    j = block(zero(3, 3), eye(3), scale(-1, eye(3)), zero(3, 3))
    n2 = mul(n, n)
    require(n2 != zero(6, 6) and mul(n2, n) == zero(6, 6), "nilpotence index")
    d = add(eye(6), scale(t, n))
    q8 = add(scale(8, eye(6)), add(scale(4*t, n), scale(-t*t, n2)))
    require(mul(q8, q8) == scale(64, d), "square root after clearing 8")
    require(mul(mul(tr(q8), j), q8) == scale(64, mul(j, d)), "square-root isometry")
    print("ok  Six rational roots, duals, degrees, bad primes and an index-three isometry")


def cut_examples():
    # Work in F_p[Y]/(Y^2-uY-v), retaining nilpotent quotients.
    checked = 0
    for p in (2, 3, 5, 7):
        for u, v in product(range(p), repeat=2):
            if v == 0:
                continue
            for a, b in product(range(p), repeat=2):
                # Multiplication by a+bY in the basis 1,Y.
                mat = [[a, b*v], [b, a+b*u]]
                if det2(mat) % p == 0:
                    continue
                values = {((a*s+b*v*t) % p, (b*s+(a+b*u)*t) % p)
                          for s, t in product(range(p), repeat=2)}
                require(len(values) == p*p, "unique two-coefficient interpolation")
                checked += 1
        for root in range(1, p):
            # Y-root has square zero in the doubled-root quotient.
            nil = [[-root, -root**2], [1, root]]
            require(all(x % p == 0 for row in mul(nil, nil) for x in row), "double root")
            require(nil[1][0] == 1, "nonzero double-root difference")
            for boundary, value in product(range(p), repeat=2):
                slope = ((value-boundary)*pow(root, -1, p)) % p
                require((boundary+slope*root-value) % p == 0, "boundary slope")
    # A conductor after separation and a collision before it. These are
    # polynomial comparisons, not finite-point evaluations over the residue field.
    x = Poly("x")
    for branch in (0, x):
        y = branch*(branch-x)
        z = branch*y
        require(y == 0 and z == 0, "identical boundary images")
    for j in range(1, 17):
        require(x**j != 0, "power still separates branches")
        e = j+2
        require(any(2*a+3*b == e for a, b in product(range(e+1), repeat=2)),
                "cusp conductor")
    print("ok  %d invertible quadratic multipliers, doubled roots, boundary and conductor" % checked)


def relative_and_lattice():
    # A pair of lifts agreeing modulo c, with prescribed first row on one side.
    x, y, c = map(Poly, "xyc")
    h = [[1, 0], [y, 1]]
    g = mul([[1, c*x], [0, 1]], h)
    require(det2(h) == det2(g) == 1 and h[0] == [1, 0], "completion pair")
    # Both orders reduce to the identity. Only left multiplication fixes the row.
    wrong = mul(g, adj2(h))
    require(wrong == [[1, c*x], [0, 1]] and wrong[0] != g[0], "reversed product")
    require(mul([g[0]], adj2(wrong)) != [[1, 0]], "reversed alignment")
    rel = mul(adj2(h), g)
    require(rel[0] == g[0], "relative first row")
    expected = add(eye(2), scale(c, [[x*y, x], [-x*y*y, -x*y]]))
    require(rel == expected and det2(rel) == 1, "relative reduction and determinant")
    require(mul([g[0]], adj2(rel)) == [[1, 0]], "relative alignment")
    a, b, s, z = map(Poly, "absz")
    r = [[a, b]]
    n = [[-b+s*x], [a+s*y]]
    ell = [[n[1][0], -n[0][0]]]
    outer = mul(n, ell)
    u = add(scale(s, eye(2)), scale(-1, outer))
    v = add(scale(s, eye(2)), outer)
    require(mul(ell, n) == [[0]] and mul(outer, outer) == zero(2, 2), "nilpotent")
    require(det2(u) == s*s and det2(v) == s*s, "determinants")
    require(mul(u, v) == mul(v, u) == scale(s*s, eye(2)), "two-sided products")
    expected = scale(s*s, add(scale(z, r), scale(1-s*z, [[-y, x]])))
    error = add(mul(r, u), scale(-1, expected))
    require(error == scale(s*(1-a*x-b*y-s*z), ell), "exact Bezout error")
    # A second copy with unrelated variables checks multiplication of frames.
    t, k, m = map(Poly, "tkm")
    v2 = add(scale(t, eye(2)), mul([[k], [m]], [[m, -k]]))
    require(det2(mul(u, v2)) == s*s*t*t, "multiplicative determinants")
    count = 0
    for p in (2, 3, 5):
        mod = p*p
        for aa, bb in product(range(mod), repeat=2):
            if aa % p == bb % p == 0:
                continue
            xx, yy = (pow(aa, -1, p), 0) if aa % p else (0, pow(bb, -1, p))
            h1, h2 = -bb+p*xx, aa+p*yy
            mat = [[p-h1*h2, h1*h1], [-h2*h2, p+h1*h2]]
            image = {((mat[0][0]*i+mat[0][1]*j) % mod,
                      (mat[1][0]*i+mat[1][1]*j) % mod)
                     for i, j in product(range(mod), repeat=2)}
            kernel = {(i, j) for i, j in product(range(mod), repeat=2) if (aa*i+bb*j) % mod == 0}
            require(image == kernel, "exact finite cyclic kernel")
            count += 1
    print("ok  Relative first row, reduction and alignment, square step, product and %d finite row kernels" % count)


def integral_symbol():
    a, j, b, h, x, y, z = map(Poly, "ajbhxyz")
    d = 1-a
    J = [[0, 1], [-1, 0]]
    form = block(J, zero(2, 2), zero(2, 2), J)
    # Simultaneous change of odd and even positions in the two planes.
    odd = [[1, 0, 0, 0], [0, 1, 0, -1], [1, 0, 1, 0], [0, 0, 0, 1]]
    # Right action of the shear with v=(-d,0) and lambda=-j.
    move = [[1, -j, -d, 0], [0, 1, 0, 0],
            [0, 0, 1, 0], [0, d, 0, 1]]
    for m in [odd, move]:
        require(mul(mul(m, form), tr(m)) == form, "pair operation in Sp4")
    rows = mul([[a, j, d, j], [0, 0, d, j]], odd)
    rows = mul([[1, 0], [-d, 1]], rows)
    require(rows == [[1, j, d, 0], [0, -d*j, a*d, j]], "sum of pairs")
    require(mul(rows, move) == [[1, 0, 0, 0], [0, 0, a*d, j]], "integral weak relation")
    # Transfer congruence after multiplication by h. Use unrelated symbolic lifts.
    X = [[Poly("x%d" % i), Poly("y%d" % i)] for i in range(2)]
    Z = [[Poly("z%d" % i), Poly("t%d" % i)] for i in range(2)]
    def scaled_transfer(w):
        return block(scale(-h*h, J), scale(h, w), scale(-h, tr(w)),
                     add(J, scale(-1, mul(mul(tr(w), J), w))))
    c = block(eye(2), mul(J, Z), zero(2, 2), eye(2))
    require(mul(mul(tr(c), scaled_transfer(X)), c) ==
            scaled_transfer(add(X, scale(h, Z))), "alternating transfer")
    # Integral square completion with the Bezout error kept as a polynomial.
    m = [[0, a, b, h], [-a, 0, z, -y], [-b, -z, 0, x], [-h, y, -x, 0]]
    pivot = mul(m, [[-x], [1], [h], [-b]])
    pf = a*x+b*y+h*z
    require(pivot == [[a], [pf], [-z], [y]], "square pivot")
    transvection = add(eye(2), scale(a, mul([[y], [z]], [[z, -y]])))
    require(det2(transvection) == 1, "square transvection")
    residual = mul([[b-a*z, h+a*y]], transvection)
    require(residual == add([[b-a*a*x*z, h+a*a*x*y]], scale(a*(pf-1), [[z, -y]])),
            "square correction")
    # Here inv is the alternating inverse numerator. Keep the full Pfaffian.
    inv = [[0, -x, -y, -z], [x, 0, -h, b], [y, h, 0, -a], [z, -b, a, 0]]
    unit, null = eye(4), zero(4, 4)
    require(mul(m, inv) == mul(inv, m) == scale(pf, unit), "inverse numerator")
    basis = scale(-1, form)
    negative = [[0, -x, b, h], [x, 0, z, -y], [-b, -z, 0, -a], [-h, y, a, 0]]
    require(mul(mul(tr(basis), inv), basis) == negative, "opposite triple")
    graph = block(unit, null, m, unit)
    gram = mul(mul(tr(graph), block(m, null, null, inv)), graph)
    require(gram == block(scale(1-pf, m), scale(-pf, unit), scale(pf, unit), inv),
            "graph with Bezout error")
    # At Pfaffian one a single shear removes the remaining alternating block.
    upper = [[-inv[i][j] if i < j else 0 for j in range(4)] for i in range(4)]
    shear = block(unit, upper, null, unit)
    split = block(null, scale(-1, unit), unit, inv)
    require(mul(mul(tr(shear), split), shear) == block(null, scale(-1, unit), unit, null),
            "split the inverse pair")
    print("ok  Integral addition, transfer, square pivot and opposite triple")


def obstruction_examples():
    t, p = Poly("T"), Poly("p")
    for n in range(1, 13):
        inv = sum((p*t)**j for j in range(n))
        require((1-p*t)*inv == 1-(p*t)**n, "geometric series remainder")
    for prime in (2, 3, 5):
        residual = (1-prime*t)*(1+prime*t)-1
        require(all(x % (prime**2) == 0 for x in residual.d.values()),
                "polynomial inverse for a nilpotent prime")
    c = [[0, 1], [0, 0]]
    n = block(c, zero(2, 2), zero(2, 2), tr(c))
    j = block(zero(2, 2), eye(2), scale(-1, eye(2)), zero(2, 2))
    q = block(add(eye(2), scale(t, c)), zero(2, 2), zero(2, 2), eye(2))
    require(mul(n, n) == zero(4, 4), "square-zero obstruction example")
    require(mul(mul(tr(q), j), q) == mul(j, add(eye(4), scale(t, n))),
            "standard alternating pencil")
    u1, u2 = [[p*p, 0], [0, 1]], [[1, 0], [t, p*p]]
    require(mul(u1, u2) == [[p*p, 0], [t, p*p]], "singular first layer example")
    require(det2(u1) == det2(u2) == p*p, "thickness of the two cyclic stages")
    x, y = Poly("x"), Poly("Y")
    w = y*(y-x)
    z = y*w
    require(z*z == x*w*z + w**3, "boundary relation")
    print("ok  Inverse remainders, nilpotent primes, standard pencil, layer and boundary examples")


def companion_and_mates():
    """Check the block elimination with symbolic subdiagonal and coefficients."""
    z = Poly("Z")
    for size in (1, 2, 3, 4, 7, 12):
        coefficients = [Poly("q%d" % i) for i in range(1, size + 1)]
        companion = zero(size, size)
        for i in range(size):
            if i:
                companion[i][i-1] = 1
            companion[i][-1] = -coefficients[size-1-i]
        a = add(eye(size), scale(-z, companion))
        for i in range(1, size):
            a[i] = [u + z*v for u, v in zip(a[i], a[i-1])]
        expected = eye(size)
        expected[-1][-1] = 1 + sum(q*z**j for j, q in enumerate(coefficients, 1))
        for j in range(size-1):
            a[j][-1] = 0  # Clear by a multiple of the j-th coordinate column.
        require(a == expected, "companion elimination")
    # Row convention. The added mate must preserve the pairing for every sign.
    count = 0
    for size in (4, 6, 8):
        form = zero(size, size)
        for i in range(size):
            form[i][i ^ 1] = (-1)**i
        for i, j in product(range(size), repeat=2):
            if i == j:
                continue
            e = eye(size)
            e[i][j] = z
            if j != (i ^ 1):
                e[j ^ 1][i ^ 1] = -((-1)**(i+j))*z
            require(mul(mul(e, form), tr(e)) == form, "symplectic mate sign")
            count += 1
    print("ok  Six symbolic companion eliminations and %d paired row additions" % count)


def main():
    shears()
    alternating()
    powers()
    companion_and_mates()
    cut_examples()
    relative_and_lattice()
    integral_symbol()
    obstruction_examples()
    print("PASS  Exact algebraic and finite checks only")


if __name__ == "__main__":
    main()
