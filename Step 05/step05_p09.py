def calculate_area(width, height):
    area = width * height
    return area

def calculate_perimeter(width, height):
    perimeter = (width + height) * 2
    return perimeter

width = float(input("Enter a width value: "))
height = float(input("Enter a height value: "))

area = calculate_area(width, height)
perimeter = calculate_perimeter(width, height)

print(f"Area:       {area:.1f}")
print(f"Perimeter:  {perimeter:.1f}")