contacts ={}

def add_contact(name,phone):
    contacts[name] = phone
    print(f"added{name}")

def find_contact(name):
    return contacts.get(name,"Not Found")

def list_all():
    for name, phone in contacts.items():
        print(f"{name}: {phone}")

add_contact("Alice", "040-1234567")
add_contact("Bob", "050-9876543")
print(find_contact("Alice"))
print(find_contact("Charlie"))
list_all()