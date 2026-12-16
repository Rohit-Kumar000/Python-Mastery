species = input("Enter pet species (Dog/Cat): ").lower()
age = int(input("Enter pet age: "))

if species == "dog":
    if age < 2:
        print("Recommendation: Puppy food")
    else:
        print("Recommendation: Adult dog food")

elif species == "cat":
    if age < 1:
        print("Recommendation: Kitten food")
    elif age > 5:
        print("Recommendation: Senior cat food")
    else:
        print("Recommendation: Adult cat food")

else:
    print("Invalid pet species!")