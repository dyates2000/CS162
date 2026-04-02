# rectangle area function
def rect_area(length, width):
    # just length times width
    return length * width

# surface area of a rectangular solid
def rect_surface_area(length, width, height):
    # using the rect_area function so I don't redo math
    lw = rect_area(length, width)
    lh = rect_area(length, height)
    wh = rect_area(width, height)

    # each face happens twice
    surface = 2 * (lw + lh + wh)
    return surface

# main program starts here
# (user enters the dimensions)
length = int(input("Enter the length: "))
width = int(input("Enter the width: "))
height = int(input("Enter the height: "))

# call the surface area function
surface = rect_surface_area(length, width, height)

# print everything out
print("\nRectangular Solid Dimensions:")
print("Length:", length)
print("Width:", width)
print("Height:", height)
print("Surface area of the rectangular solid:", surface)