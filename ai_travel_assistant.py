import openai

client = openai
openai.api_key = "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"

class AITravelAssistant:
    def generate_itinerary(self, destination):
        prompt = f"""
        Create a day-by-day travel itinerary for {destination.city}, {destination.country}
        from {destination.start_date} to {destination.end_date}.
        Budget: {destination.budget} USD.
        Activities: {', '.join(destination.activities)}.
        """

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['choices'][0]['message']['content']

    def generate_budget_tips(self, destination):
        prompt = f"""
        Suggest 5 budget-saving travel tips for a trip to {destination.city}, {destination.country}
        with a budget of {destination.budget} USD.
        """

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['choices'][0]['message']['content']