from model.item import ItemModel
from view.console_view import ConsoleView


class ItemController:
    def __init__(self, model=None, view=None):
        self.model = model or ItemModel()
        self.view = view or ConsoleView()

    def run(self):
        actions = {
            "1": self._list_items,
            "2": self._add_item,
            "3": self._remove_item,
        }
        while True:
            self.view.show_menu()
            choice = self.view.prompt_choice()
            if choice == "4":
                self.view.show_message("Bye!")
                break
            action = actions.get(choice)
            if action is None:
                self.view.show_message("Invalid option.")
                continue
            action()

    def _list_items(self):
        self.view.show_items(self.model.all())

    def _add_item(self):
        name = self.view.prompt_item_name()
        item = self.model.add(name)
        self.view.show_message(f"Added: {item}")

    def _remove_item(self):
        item_id = self.view.prompt_item_id()
        try:
            removed = self.model.remove(int(item_id))
        except ValueError:
            removed = False
        message = "Removed." if removed else "Item not found."
        self.view.show_message(message)
