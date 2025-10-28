P = {' ', ',', '.', ';', ':', '!', '?', '-', '_'}

str1 = input('Введіть фрагмент тексту для множини A:\n')
A = set(str1).difference(P)

str2 = input('Введіть фрагмент тексту для множини B:\n')
B = set(str2).difference(P)

str3 = input('Введіть фрагмент тексту для множини C:\n')
C = set(str3).difference(P)

LeftSet = A.union(C.difference(B))

RightSet = ((A.union(C)).difference(B)).union(A.intersection(C))

print('A ∪ (C \\ B) = ', LeftSet)
print('(A ∪ C \\ B) ∪ (A ∩ C) = ', RightSet)

if LeftSet == RightSet:
    print('Множини рівні ')
else:
    print('Множини НЕ рівні ')