import json

with open("books.json", "r") as file:
    books = json.load(file)

while True:
    title = input("Enter book title (or q to quit): ")

    if title.lower() == "q":
        break

    found = False

    for book in books:
        if book["title"].lower() == title.lower():
            print("Year:", book["year"])
            print("Pages:", book["pages"])
            print("Language:", book["language"])
            print("Author:", book["author"])
            print("Country:", book["country"])
            found = True
            break

    if not found:
        print("Book not found")