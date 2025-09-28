#problem:Distance conversion of metric units where input can be in km,m,miles
unit=input("Enter the unit(km/m/miles): ")
distance=float(input("Enter the distance: "))
if unit=="km":
    meter=distance*1000
    miles=distance*0.621371
    print({"Meter":meter,"Miles":miles},sep="\n")
if unit=="m":
    km=distance/1000
    miles=distance*0.000621371
    print({"Km":km,"Miles":miles},sep="\n")
if unit=="miles":
    km=distance*1.60934
    meter=distance*1609.34
    print({"Km":km,"Meter":meter},sep="\n")
#Stop