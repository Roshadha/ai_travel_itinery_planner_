class Destination:
    def __init__(self, city, country, start_date, end_date, budget, activities):
        self.city = city
        self.country = country
        self.start_date = start_date
        self.end_date = end_date
        self.budget = budget
        self.activities = activities

    def update_details(self, city=None, country=None, start_date=None, end_date=None, budget=None, activities=None):
        if city: self.city = city
        if country: self.country = country
        if start_date: self.start_date = start_date
        if end_date: self.end_date = end_date
        if budget: self.budget = budget
        if activities: self.activities = activities

    def __str__(self):
        return f"{self.city}, {self.country} | {self.start_date} to {self.end_date} | ${self.budget} | Activities: {', '.join(self.activities)}"

    def to_dict(self):
        return {
            "city": self.city,
            "country": self.country,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "budget": self.budget,
            "activities": self.activities
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)