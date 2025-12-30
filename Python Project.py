# ==================================================
# EXPERT SYSTEM FOR PLANT DISEASE DIAGNOSIS
# FORWARD CHAINING METHOD
# ==================================================

print("+--------------------------------------------------+")
print("|     Welcome to the Expert System Program         |")
print("|   Plant Disease Diagnosis Based on Symptoms      |")
print("|          Forward Chaining Method                 |")
print("+--------------------------------------------------+\n")

# ==================================================
# KNOWLEDGE BASE (SYMPTOMS)
# ==================================================
symptoms = {
    "G1": "Leaves yellowing",
    "G2": "Leaves with brown spots",
    "G3": "Leaves wilting",
    "G4": "Roots rotting",
    "G5": "Stem rotting",
    "G6": "Leaves with holes",
    "G7": "Presence of white fungus",
    "G8": "Growth stunted",
    "G9": "Leaves curling",
    "G10": "Plant dies suddenly",
    "G11": "Leaves with mosaic color",
    "G12": "Leaf surface powdery"
}

# ==================================================
# RULE BASE
# ==================================================
rules = [
    {"if": ["G1", "G2", "G6"], "then": "Leaf Blight"},
    {"if": ["G2", "G6", "G12"], "then": "Leaf Spot"},
    {"if": ["G3", "G4", "G10"], "then": "Root Rot"},
    {"if": ["G3", "G8", "G10"], "then": "Fusarium Wilt"},
    {"if": ["G1", "G2", "G12"], "then": "Leaf Rust"},
    {"if": ["G2", "G6", "G8"], "then": "Anthracnose"},
    {"if": ["G1", "G9", "G11"], "then": "Yellow Virus"},
    {"if": ["G7", "G12", "G8"], "then": "Powdery Mildew"},
    {"if": ["G5", "G4", "G10"], "then": "Stem Rot"},
    {"if": ["G9", "G11", "G8"], "then": "Mosaic"}
]

# ==================================================
# SYMPTOM INPUT (FACTS) - YES / NO ONLY
# ==================================================
print("=== PLANT DISEASE DIAGNOSIS EXPERT SYSTEM ===")
print("Answer the following questions with yes or no\n")

facts = []

for code, description in symptoms.items():
    while True:
        answer = input(f"Does the plant exhibit {description}? (yes/no): ").lower()
        if answer == "yes":
            facts.append(code)
            break
        elif answer == "no":
            break
        else:
            print("Invalid input! Please enter 'yes' or 'no'.")

# ==================================================
# FORWARD CHAINING PROCESS
# ==================================================
results = []

for rule in rules:
    condition_met = True
    for condition in rule["if"]:
        if condition not in facts:
            condition_met = False
            break
    if condition_met:
        results.append(rule["then"])

# ==================================================
# DIAGNOSIS RESULT OUTPUT
# ==================================================
print("\n+==================================================+")
print("|                 DIAGNOSIS RESULT                 |")
print("+==================================================+")

if results:
    print("| Status : DIAGNOSIS FOUND                        |")
    print("+--------------------------------------------------+")
    print("| Detected diseases:                              |")
    for i, disease in enumerate(results, start=1):
        print(f"|  {i}. {disease:<43}|")
else:
    print("| Status : DIAGNOSIS NOT FOUND                     |")
    print("+--------------------------------------------------+")
    print("| Disease cannot be determined based on the       |")
    print("| provided symptoms.                              |")

print("+==================================================+")
print("| Thank you! Program completed.                    |")
print("+==================================================+")