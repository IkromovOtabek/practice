print("\n=== Numberlar ===\n")
# in JAVA, variable is a name storage location
# in Python, variable is a name that references

count = 1000
count_typesa = type(count)
print(f"count: {count}, count_type: {count_typesa}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(f"result1: {result1}, result2: {result2}")

print("\n=== Stringlar ===")
# METHODS: upper(), lower(), title(), find(), replace()

course = "AI Python FullStack"

result = (type(course))
print(f"the result (1): {result}")

result = course.title()
print(f"\nthe result(2): {result}")

result = course.upper()
print(f"\nthe result(3): {result}")

# agar orginal qiymatni o'zartirish xoxlasak result o'rniga course ni yozishimiz kerak
result = course.replace("FullStack", "MasterClass")
print(f"\nthe result(4): {result}")

print(f"\nthe original course: {course}")


print("\n=== Boolean ===")
# Functions > type(), input(), bool(), int(), str(), etc.

y = input("Give your value for y: ")
print("y ", y)

result = y.isnumeric()
print(f"the input value is numeric: {result}")

# TRUTHY AND FALSY VALUES:
# TRUTHY > 1, 0.1, " ", [1], (1,), {1: "one"}, etc.
# FALSY > 0, 0.0, "", [], (), {}, None, False, etc. 
# *******truth bo'lishi uchun falsy dagi barcha bosh elementlar bolsaxam 1 ta trusyga aloqador qiymatga ega element bo'lsa bas truthy ga aylanadi *****

test_falsy = "" or False or None # bu yerda esa false chunki bu yerda qiymat yo'q elementlar mavjud 
print("THE FALSY", bool(test_falsy))

test_truthy = "" or False or None or 0 or 100 # bu yerda bitta gina truthyga aloqadir qiymat mavjudligi sababli true qaytarmoqda
print("THE FALSY", bool(test_truthy))
