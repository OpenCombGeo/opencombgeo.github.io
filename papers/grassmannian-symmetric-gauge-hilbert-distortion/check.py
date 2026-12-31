from fractions import Fraction
for r in range(1,257):
    for j in range(1,r+1):
        m2=max(Fraction(m,min(m,j)**2) for m in range(1,r+1))
        assert m2==max(Fraction(1),Fraction(r,j*j))
        assert Fraction(j)*m2==max(Fraction(j),Fraction(r,j))
print("Ky Fan rational squared endpoint checks r<=256: PASS")
