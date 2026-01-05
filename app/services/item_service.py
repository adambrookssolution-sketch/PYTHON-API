from typing import List, Optional


class ItemService:
    def __init__(self):
        self.items = []

    def get_all(self) -> List[dict]:
        return self.items

    def get_by_id(self, item_id: int) -> Optional[dict]:
        for item in self.items:
            if item.get("id") == item_id:
                return item
        return None

    def create(self, data: dict) -> dict:
        self.items.append(data)
        return data

    def update(self, item_id: int, data: dict) -> Optional[dict]:
        for i, item in enumerate(self.items):
            if item.get("id") == item_id:
                self.items[i] = {**item, **data}
                return self.items[i]
        return None

    def delete(self, item_id: int) -> bool:
        for i, item in enumerate(self.items):
            if item.get("id") == item_id:
                self.items.pop(i)
                return True
        return False
