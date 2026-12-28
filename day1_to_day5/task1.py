# Qualcomm AI Challenge - Computing Baseline Assessment

print("COMPUTING BASELINE ASSESSMENT")

score = 0

a = input("Can Python be used for AI development? (yes/no): ")
if a.lower() == "yes":
    score += 1

b = input("Is Windows an operating system? (yes/no): ")
if b.lower() == "yes":
    score += 1

c = input("Does AI use data to make predictions? (yes/no): ")
if c.lower() == "yes":
    score += 1

print("\nASSESSMENT RESULTS")
print("Total Questions: 3")
print("Correct Answers:", score)
print("Baseline Score:", score, "/ 3")

print("Assessment Completed")