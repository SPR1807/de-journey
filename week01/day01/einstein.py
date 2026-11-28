
"""
def main():
    mass = int(input("What is the mass in kilograms ? "))
    c=300000000
    energy = mass*c**2
    print(energy)

def energy(mass):
    c=300000000
    return mass*c**2
    print(energy)
main()

"""

def main():
    mass = int(input("What is the mass in kilograms? "))
    result = energy(mass)
    print(result)

def energy(mass):
    c = 300000000
    return mass * c ** 2

main()