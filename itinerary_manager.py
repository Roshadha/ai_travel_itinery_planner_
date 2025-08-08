import json
from destination import Destination

class ItineraryManager:
    def __init__(self):
        self.destinations = []

    def add_destination(self, destination):
        self.destinations.append(destination)

    def remove_destination(self, city):
        self.destinations = [d for d in self.destinations if d.city.lower() != city.lower()]

    def update_destination(self, city, new_data):
        for d in self.destinations:
            if d.city.lower() == city.lower():
                d.update_details(**new_data)
                return True
        return False

    def search_destination(self, keyword):
        return [d for d in self.destinations if keyword.lower() in d.city.lower() or keyword.lower() in d.country.lower() or any(keyword.lower() in act.lower() for act in d.activities)]

    def view_all_destinations(self):
        return self.destinations

    def save_to_file(self, filename="data/itinerary.json"):
        with open(filename, "w") as f:
            json.dump([d.to_dict() for d in self.destinations], f, indent=4)

    def load_from_file(self, filename="data/itinerary.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
                self.destinations = [Destination.from_dict(d) for d in data]
        except FileNotFoundError:
            self.destinations = []