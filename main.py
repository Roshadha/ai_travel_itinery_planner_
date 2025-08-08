from itinerary_manager import ItineraryManager
from destination import Destination
from ai_travel_assistant import AITravelAssistant

def main():
    manager = ItineraryManager()
    ai = AITravelAssistant()
    manager.load_from_file()

    while True:
        print("\n--- Travel Itinerary Menu ---")
        print("1. Add Destination")
        print("2. Remove Destination")
        print("3. Update Destination")
        print("4. View All Destinations")
        print("5. Search Destination")
        print("6. AI Travel Assistance")
        print("7. Save Itinerary")
        print("8. Load Itinerary")
        print("9. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            city = input("City: ")
            country = input("Country: ")
            start_date = input("Start date (YYYY-MM-DD): ")
            end_date = input("End date (YYYY-MM-DD): ")
            budget = float(input("Budget (USD): "))
            activities = input("Activities (comma-separated): ").split(',')
            destination = Destination(city, country, start_date, end_date, budget, [a.strip() for a in activities])
            manager.add_destination(destination)
            print("✅ Destination added!")

        elif choice == "2":
            city = input("Enter city name to remove: ")
            manager.remove_destination(city)
            print("✅ Removed.")

        elif choice == "3":
            city = input("Enter city to update: ")
            print("Leave blank if no change.")
            new_data = {
                "city": input("New city: ") or None,
                "country": input("New country: ") or None,
                "start_date": input("New start date: ") or None,
                "end_date": input("New end date: ") or None,
                "budget": float(input("New budget: ") or 0) or None,
                "activities": input("New activities (comma-separated): ").split(',') or None
            }
            if manager.update_destination(city, new_data):
                print("✅ Updated.")
            else:
                print("❌ Not found.")

        elif choice == "4":
            for d in manager.view_all_destinations():
                print(d)

        elif choice == "5":
            keyword = input("Search by keyword: ")
            results = manager.search_destination(keyword)
            for r in results:
                print(r)

        elif choice == "6":
            city = input("Enter city for AI itinerary: ")
            found = next((d for d in manager.destinations if d.city.lower() == city.lower()), None)
            if found:
                print("\n🧠 AI Itinerary:\n")
                print(ai.generate_itinerary(found))
                print("\n💰 Budget Tips:\n")
                print(ai.generate_budget_tips(found))
            else:
                print("❌ Destination not found.")

        elif choice == "7":
            manager.save_to_file()
            print("✅ Saved.")

        elif choice == "8":
            manager.load_from_file()
            print("📂 Loaded.")

        elif choice == "9":
            manager.save_to_file()
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()