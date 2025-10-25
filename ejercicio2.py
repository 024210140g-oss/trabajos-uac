def suma_naturales(n):
    if n == 0:
        return 0
    else:
        return n + suma_naturales(n-1)
print(f"\nSuma de números naturales hasta 10: {suma_naturales(10)}")