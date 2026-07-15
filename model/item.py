class Item:
    def __init__(self, item_id, name):
        self.item_id = item_id
        self.name = name

    def __str__(self):
        return f"[{self.item_id}] {self.name}"


class ItemModel:
    def __init__(self):
        self._items = []
        self._next_id = 1

    def add(self, name):
        item = Item(self._next_id, name)
        self._items.append(item)
        self._next_id += 1
        return item

    def remove(self, item_id):
        item = self.find(item_id)
        if item is None:
            return False
        self._items.remove(item)
        return True

    def find(self, item_id):
        for item in self._items:
            if item.item_id == item_id:
                return item
        return None

    def all(self):
        return list(self._items)
