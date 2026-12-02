# Nikita Ivtsenkov 02.12.26

# Genereeri ja kuva arvud arvud 1-20
for i in range(1,21):
    print(i, end=" ")




print()
# Kasuta loendit
numbrid = [60, 5, 4, 42, 99, 67, 47, 22, 34, 8, 85, 50, 94, 39, 54, 83, 27, 40, 17, 75]

# Leia paaris ja paaritud arvud ning lisa oma loendisse
# Kuva paaris ja paritute arvude summad
paarid = []
paaritud = []
for nr in numbrid:
    if nr%2 == 0:
        print(nr,"- paaris")
        paarid.append(nr)
    else:
        print(nr,"- paaritu")
        paaritud.append(nr)




print("Paaris summa:" ,sum(paarid))
print("Paaritute summa:" ,sum(paaritud))










