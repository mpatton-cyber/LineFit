def linear (m, x, b):
    return m*x+b
def slope_units (x_unit, y_unit):
    x=x_unit.rstrip("s")
    y=y_unit.rstrip("s")
    print(x, "=x")
    return y + "/" + x
def print_equation (m, b, x_unit, y_unit):
    print("The equation of the line is: y = ", m, slope_units(x_unit, y_unit), "x +", b, y_unit)
    
