# Q11. Create a text file containing student marks. Read the file and display the topper, average marks, and students scoring below average.
# 1. Create file
with open('marks.txt', 'w') as f:
    f.write("Alice:85,Bob:72,Charlie:91,David:65,Eve:78")

# 2. Process data
with open('marks.txt', 'r') as f:
    marks = {n: int(m) for n, m in (x.split(':') for x in f.read().split(','))}

avg = sum(marks.values()) / len(marks)
topper = max(marks, key=marks.get)

# 3. Output
print(f"Topper: {topper} ({marks[topper]})")
print(f"Average: {avg:.1f}")
print("Below Average:", [n for n, m in marks.items() if m < avg])
#--------------------- output:---------------------
# Topper: Charlie (91)
# Average: 77.8
# Below Average: ['Bob', 'David', 'Eve']