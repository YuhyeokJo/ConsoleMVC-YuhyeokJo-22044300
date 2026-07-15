class ConsoleView:
    MENU = """
==== Menu ====
1. List items
2. Add item
3. Remove item
4. Exit
"""

    def show_menu(self):
        print(self.MENU)

    def prompt_choice(self):
        return input("Select an option: ").strip()

    def prompt_item_name(self):
        return input("Enter item name: ").strip()

    def prompt_item_id(self):
        return input("Enter item id: ").strip()

    def show_items(self, items):
        if not items:
            print("(no items)")
            return
        for item in items:
            print(item)

    def show_message(self, message):
        print(message)
