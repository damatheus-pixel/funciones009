def dvRut(rut):
    if len(rut)>8:
        rut= "0"+rut
    factor=3
    suma=0
    for x in Rut:
        num=int(x)
        mult = num*factor
        print(f"{factor} x {x} = {mult}")
        suma += mult 
        factor -= 1
        if factor==1:
            factor=7
    print(f"Suma:{suma}")
    resto= suma % 11
    dv= 11 - resto
    if dv<9:
        if dv==10:
            return("K")
        else:
            return("0")
    else:
        print(f"DV: {dv}")
        