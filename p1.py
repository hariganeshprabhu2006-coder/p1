contacts= {}

def add_contact(name,phone):
    contacts[name]=phone

def search_contact(name):
    return contacts.get(name, "Not found")


if __name__=="__main__":
    add_contact("Arun","9789231504")
    add_contact("Priya","8838285375")
    print("Arun's number:",search_contact("Arun"))
    print("Priya's number:",search_contact("Priya"))




