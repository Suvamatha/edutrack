PAGE_SIZE = 3

ITEMS = [
    "apple",
    "banana",
    "cherry",
    "date",
    "elderberry",
    "fig",
    "grape",
    "honeydew",
]


def reverse_text(text):
    return text[::-1]


def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def shorten(text, limit):
    if len(text) <= limit:
        return text
    return text[:limit] + "..."


def mask_number(number):
    if len(number) <= 4:
        return number
    return "*" * (len(number) - 4) + number[-4:]

def maskss_number(number):
    if(len(number) <=6):
        return number
    return number[:3] + "*"*(len(number)-6) + number[-3:]


def get_page(page):
    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE
    return ITEMS[start:end]


def main():
    while True:
        choice = input(
            "\n--- Text Toolbox ---\n"
            "1. Reverse text\n"
            "2. Palindrome check\n"
            "3. Shorten text\n"
            "4. Mask a number\n"
            "5. Browse pages\n"
            "6. masskss number\n"
            "e. Exit\n"
            "Enter your choice: "
        ).strip().lower()

        if choice == "e":
            print("Good Bye")
            break

        elif choice == "1":
            text = input("Enter text: ")
            print("Reversed:", reverse_text(text))

        elif choice == "2":
            text = input("Enter text: ")
            if is_palindrome(text):
                print("Yes, it is a palindrome")
            else:
                print("No, it is not a palindrome")

        elif choice == "3":
            text = input("Enter text: ")
            try:
                limit = int(input("Maximum characters: "))
                if limit < 1:
                    print("Limit must be at least 1")
                else:
                    print("Shortened:", shorten(text, limit))
            except ValueError:
                print("Please enter a whole number")

        elif choice == "4":
            number = input("Enter number: ").replace(" ", "")
            print("Masked:", mask_number(number))

        elif choice == "5":
            try:
                page = int(input("Enter page number: "))
                if page < 1:
                    print("Page number must be at least 1")
                else:
                    items = get_page(page)
                    if not items:
                        print("No such page")
                    else:
                        print(f"--- Page {page} ---")
                        for item in items:
                            print(item)
            except ValueError:
                print("Please enter a whole number")

        elif choice == "6":
            number = input("Enter the value to massksss the number").replace(" ", "")
            print ("Makseeeeddds: ", maskss_number(number))

        else:
            print("Invalid choice")


main()