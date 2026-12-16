def cel_to_FH(celcius):
    FH = float((celcius * 1.8) + 32)
    return FH

cel = float(input('Enter the temperature in Celcius: '))
farnheit = cel_to_FH(cel)
print(f"{cel}c in farnheit is {farnheit:.1f}F")

# metres to centimetres conversion
def metres_to_cms(m):
    cm = float(m/100)
    return cm
metres = float(input('Input he value in metres : '))
Centimeters = metres_to_cms(metres)
print(f'The value in centimetres is {Centimeters:.1f}cms' )
