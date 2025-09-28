#problem:Finding the nature and roots of quadratic equation by getting user input coeeficients
#The coeeficients are taken in the form ax**2+bx+c format
a=int(input("Enter x**2 coefficient:"))
b=int(input("Enter x coefficient:"))
c=int(input("Enter the constant:"))
D=(b**2)-(4*a*c)
if D>0:
    print("Distinct roots")
    root1=(-b+D**0.5)/(2*a)
    root2=(-b-D**0.5)/(2*a)
    print({"Root1":root1,"Root2":root2})
elif D==0:
    print("Equal roots")
    roots=(-b)/(2*a)
    print("Roots:",roots)
else:
    print("Roots are imaginary!")
#stop
