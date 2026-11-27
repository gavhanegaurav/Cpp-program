# Experiment No-3

# Create a list of assignments
assignments = ["DBMS", "Python", "DSA", "Software Engineering"]

print("Assignments List:")
print(assignments)

# Add a new assignment
new_assignment = input("\nEnter a new assignment: ")
assignments.append(new_assignment)

print("\nList after adding a new assignment:")
print(assignments)

# Remove a completed assignment
completed_assignment = input("\nEnter the completed assignment: ")

if completed_assignment in assignments:
    assignments.remove(completed_assignment)
    print("\nAssignment removed successfully.")
else:
    print("\nAssignment not found.")

# Print the updated list
print("\nUpdated Assignments List:")
print(assignments)
