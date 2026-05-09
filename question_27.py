# Q27. Create tuples containing student names and courses. Convert them into sets to identify students enrolled in multiple courses.
# Create tuples
course1 = ("Alice", "Bob", "Charlie")
course2 = ("Bob", "David", "Eve")
# Convert to sets
set_course1 = set(course1)
set_course2 = set(course2)
# Identify students enrolled in multiple courses
students_in_multiple_courses = set_course1.intersection(set_course2)
print("Students enrolled in multiple courses:", students_in_multiple_courses)
#--------------------- output:---------------------
# Students enrolled in multiple courses: {'Bob'}
    