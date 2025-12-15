print("Enrollment System")

name = input("Fulname: ")
address = input("Address: ")
age = input("Age: ")

courses = ["BSIT", "BSCS", "BSCPE"]
rate_per_subject = 1500

print("\nAvailable Courses:")
for i, course in enumerate(courses, 1):
	print(f"{i}. {course}")

course_choice = int(input("Select course Number: "))
selected_course = courses[course_choice - 1]

subjects = int(input("Number of Subjects: "))
total_payment = subjects * rate_per_subject


print("\n==== Enrollment Summary ====")
print(f"Name: {name}")
print(f"Address: {address}")
print(f"Age: {age}")
print(f"Course: {selected_course}")
print(f"Subjects: {subjects}")
print(f"Total Payment: PHP {total_payment}")
print("Thank You!!!!")
