contacts = {}

def add_contact(name, phone, email=""):
    if name in contacts:
        print(f"{name} already exists!")
        return
    contacts[name] = {"phone": phone, "email": email}
    print(f"✓ Added {name}")

def find_contact(name):
    if name in contacts:
        info = contacts[name]
        return f"{name} → {info['phone']} | {info['email']}"
    return f"✗ {name} not found"

def list_all():
    if not contacts:
        print("No contacts yet.")
        return
    print(f"\n--- {len(contacts)} contacts ---")
    for name, info in contacts.items():
        print(f"  {name}: {info['phone']}")

def delete_contact(name):
    if name in contacts:
        del contacts[name]
        print(f"✓ Deleted {name}")
    else:
        print(f"✗ {name} not found")

# Test it
add_contact("Alice", "040-1234567", "alice@email.com")
add_contact("Bob", "050-9876543")
add_contact("Alice", "999")   # should say already exists
print(find_contact("Alice"))
print(find_contact("Charlie"))
list_all()
delete_contact("Bob")
list_all()