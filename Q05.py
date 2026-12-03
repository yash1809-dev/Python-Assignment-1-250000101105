# Q05: Demonstrate the use of valid and invalid Python identifiers

# Valid identifiers (start with letter or underscore, followed by letters, digits, or underscores)
name = "Yash"
_roll_no = 250000101105
student1 = "B.Tech Student"
totalMarks = 95

print("Valid identifiers:")
print("name =", name)
print("_roll_no =", _roll_no)
print("student1 =", student1)
print("totalMarks =", totalMarks)

# Invalid identifiers (commented out because they cause SyntaxError if executed):
# 1student = "Alice"   # Cannot start with a digit
# total-marks = 90     # Hyphen '-' is not allowed
# class = "CSE"        # 'class' is a reserved Python keyword
# my name = "Yash"     # Spaces are not allowed

print("\nChecking identifier validity using isidentifier():")
for candidate in ["name", "_roll_no", "1student", "total-marks", "my name"]:
    print(f"{candidate!r} -> valid? {candidate.isidentifier()}")
