import math

def area(dim1, dim2=None):
    if dim2 is None:
        return math.pi * (dim1 ** 2)
    else :
        return dim1 * dim2
circle_area = area(5)
print("Area of circle:",circle_area)

rect_area = area(5,10)
print("Area of rectangle:",rect_area)
    