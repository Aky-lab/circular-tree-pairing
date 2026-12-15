def folded(x, h):
    q = 2 * h + 1
    return min(x % q, -x % q)

def image(i, j, h):
    d, s = abs(i - j), folded(i + j, h)
    assert 1 <= d < s <= h
    return (d, s)
