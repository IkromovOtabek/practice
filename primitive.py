print("\n=== Numberlar ===\n")
#in JAVA, variable is a name storage location
#in Python, variable is a name that references

count = 1000
count_typesa = type(count)
print(f"count: {count}, count_type: {count_typesa}")

result1 = count.bit_count() #method
result2 = count.numerator #state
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

result = course.replace("FullStack", "MasterClass") #agar orginal qiymatni o'zartirish xoxlasak result o'rniga course ni yozishimiz kerak
print(f"\nthe result(4): {result}")

print(f"\nthe original course: {course}")
