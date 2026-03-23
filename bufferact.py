user_profile = ("Alice", 30, True, "New York")

print(f"User Name: {user_profile[0]}")
print(f"Age: {user_profile[1]}")
print(f"Status: {'Active' if user_profile[2] else 'Inactive'}")

name, age, status, location = user_profile

print(f"\nUnpacked Name: {name}")
print(f"\nUnpacked Location: {location}")

print("\nProflie Details")
for detail in user_profile:
    print(f"- {detail}")