#!/usr/bin/env python3
"""
Weather CLI Application

A command-line application that interacts with the OpenWeather API
to manage weather details of cities and maintain a favourites list.
"""

import os
import sys
import urllib.request
import urllib.parse
import urllib.error
import json
from typing import List, Dict, Optional


class StateNormalizer:
    """Handles conversion between state names and abbreviations."""
    
    # Mapping of state abbreviations to full state names
    ABBREV_TO_FULL = {
        'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas',
        'CA': 'California', 'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware',
        'FL': 'Florida', 'GA': 'Georgia', 'HI': 'Hawaii', 'ID': 'Idaho',
        'IL': 'Illinois', 'IN': 'Indiana', 'IA': 'Iowa', 'KS': 'Kansas',
        'KY': 'Kentucky', 'LA': 'Louisiana', 'ME': 'Maine', 'MD': 'Maryland',
        'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota', 'MS': 'Mississippi',
        'MO': 'Missouri', 'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada',
        'NH': 'New Hampshire', 'NJ': 'New Jersey', 'NM': 'New Mexico', 'NY': 'New York',
        'NC': 'North Carolina', 'ND': 'North Dakota', 'OH': 'Ohio', 'OK': 'Oklahoma',
        'OR': 'Oregon', 'PA': 'Pennsylvania', 'RI': 'Rhode Island', 'SC': 'South Carolina',
        'SD': 'South Dakota', 'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah',
        'VT': 'Vermont', 'VA': 'Virginia', 'WA': 'Washington', 'WV': 'West Virginia',
        'WI': 'Wisconsin', 'WY': 'Wyoming', 'DC': 'District of Columbia'
    }
    
    # Reverse mapping: full state names to abbreviations
    FULL_TO_ABBREV = {v: k for k, v in ABBREV_TO_FULL.items()}
    
    @classmethod
    def normalize_state(cls, state: str) -> str:
        """Normalize state input to handle both abbreviations and full names.
        
        Args:
            state: State name or abbreviation (case-insensitive)
            
        Returns:
            Normalized state string (full name for storage, but accepts both formats)
        """
        if not state:
            return ""
        
        state = state.strip()
        state_upper = state.upper()
        
        # If it's an abbreviation, convert to full name
        if state_upper in cls.ABBREV_TO_FULL:
            return cls.ABBREV_TO_FULL[state_upper]
        
        # If it's a full name, check if we recognize it (case-insensitive)
        for full_name, abbrev in cls.FULL_TO_ABBREV.items():
            if full_name.upper() == state_upper:
                return full_name
        
        # If not found in our mapping, return the original (capitalized)
        # This allows for variations and lets the API handle it
        return state.title()
    
    @classmethod
    def get_state_abbrev(cls, state: str) -> str:
        """Get state abbreviation from full name or abbreviation.
        
        Args:
            state: State name or abbreviation
            
        Returns:
            State abbreviation
        """
        if not state:
            return ""
        
        state = state.strip()
        state_upper = state.upper()
        
        # If it's already an abbreviation
        if state_upper in cls.ABBREV_TO_FULL:
            return state_upper
        
        # If it's a full name, get the abbreviation
        state_title = state.title()
        if state_title in cls.FULL_TO_ABBREV:
            return cls.FULL_TO_ABBREV[state_title]
        
        # If not found, return original (uppercase)
        return state_upper


class WeatherAPI:
    """Handles interactions with the OpenWeather API."""
    
    def __init__(self, api_key: str):
        """Initialize the WeatherAPI with an API key.
        
        Args:
            api_key: OpenWeather API key
        """
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
    
    def get_weather(self, city_name: str, state: str = None, country: str = "US") -> Optional[Dict]:
        """Fetch weather data for a given city.
        
        Args:
            city_name: Name of the city to get weather for
            state: Optional state name (full name or abbreviation - will be normalized)
            country: Country code (default: "US")
            
        Returns:
            Weather data dictionary or None if error occurred
        """
        try:
            # Build query string: "city,state,country" or just "city,country" or "city"
            if state:
                # Try abbreviation first (more reliable for API), then fall back to full name
                state_abbrev = StateNormalizer.get_state_abbrev(state)
                # Use abbreviation if we have one, otherwise use the state as-is
                state_for_query = state_abbrev if state_abbrev and len(state_abbrev) == 2 else state
                query = f"{city_name},{state_for_query},{country}"
            else:
                query = city_name
            
            # URL encode the query to handle special characters
            encoded_query = urllib.parse.quote(query)
            url = f"{self.base_url}?q={encoded_query}&appid={self.api_key}&units=metric"
            
            with urllib.request.urlopen(url, timeout=10) as response:
                if response.status == 200:
                    data = json.loads(response.read().decode())
                    return data
                else:
                    print(f"Error: API returned status {response.status}")
                    return None
                    
        except urllib.error.HTTPError as e:
            if e.code == 401:
                print("Error: Invalid API key. Please check your OPENWEATHER_API_KEY.")
            elif e.code == 404:
                if state:
                    print(f"Error: City '{city_name}, {state}' not found.")
                else:
                    print(f"Error: City '{city_name}' not found.")
            else:
                print(f"Error: HTTP {e.code} - {e.reason}")
            return None
        except urllib.error.URLError as e:
            print(f"Error: Network connection failed - {e.reason}")
            return None
        except Exception as e:
            print(f"Error: {str(e)}")
            return None


class FavouritesManager:
    """Manages the list of favourite cities."""
    
    def __init__(self, max_favourites: int = 3):
        """Initialize the favourites manager.
        
        Args:
            max_favourites: Maximum number of favourite cities allowed
        """
        self.favourites: List[str] = []
        self.max_favourites = max_favourites
    
    def add_favourite(self, city_name: str) -> bool:
        """Add a city to favourites.
        
        Args:
            city_name: Name of the city to add
            
        Returns:
            True if successfully added, False otherwise
        """
        city_name_normalized = city_name.strip().title()
        
        if city_name_normalized in self.favourites:
            print(f"'{city_name_normalized}' is already in your favourites.")
            return False
        
        if len(self.favourites) >= self.max_favourites:
            print(f"Favourites list is full (max {self.max_favourites}). Please remove a city first.")
            return False
        
        self.favourites.append(city_name_normalized)
        print(f"'{city_name_normalized}' added to favourites.")
        return True
    
    def remove_favourite(self, city_name: str) -> bool:
        """Remove a city from favourites.
        
        Args:
            city_name: Name of the city to remove
            
        Returns:
            True if successfully removed, False otherwise
        """
        city_name_normalized = city_name.strip().title()
        
        if city_name_normalized in self.favourites:
            self.favourites.remove(city_name_normalized)
            print(f"'{city_name_normalized}' removed from favourites.")
            return True
        else:
            print(f"'{city_name_normalized}' is not in your favourites.")
            return False
    
    def get_favourites(self) -> List[str]:
        """Get the list of favourite cities.
        
        Returns:
            List of favourite city names
        """
        return self.favourites.copy()
    
    def is_full(self) -> bool:
        """Check if favourites list is full.
        
        Returns:
            True if favourites list is at maximum capacity
        """
        return len(self.favourites) >= self.max_favourites


class WeatherFormatter:
    """Formats weather data for display."""
    
    @staticmethod
    def format_weather_data(weather_data: Dict, city_name: str = None) -> str:
        """Format weather data for display.
        
        Args:
            weather_data: Weather data from API
            city_name: Override city name (optional)
            
        Returns:
            Formatted weather information string
        """
        try:
            city = city_name or weather_data['name']
            country = weather_data['sys']['country']
            description = weather_data['weather'][0]['description'].title()
            temp = weather_data['main']['temp']
            feels_like = weather_data['main']['feels_like']
            humidity = weather_data['main']['humidity']
            
            return (
                f"\n--- Weather for {city}, {country} ---\n"
                f"Description: {description}\n"
                f"Temperature: {temp:.1f}°C\n"
                f"Feels like: {feels_like:.1f}°C\n"
                f"Humidity: {humidity}%\n"
            )
        except KeyError as e:
            return f"Error: Unable to format weather data - missing field {e}"


class WeatherCLI:
    """Main CLI application class."""
    
    def __init__(self):
        """Initialize the Weather CLI application."""
        api_key = os.getenv('OPENWEATHER_API_KEY')
        if not api_key:
            print("Error: OPENWEATHER_API_KEY environment variable not set.")
            print("Please set it with your OpenWeather API key and try again.")
            sys.exit(1)
        
        self.weather_api = WeatherAPI(api_key)
        self.favourites_manager = FavouritesManager()
        self.formatter = WeatherFormatter()
    
    def display_menu(self) -> None:
        """Display the main menu."""
        print("\n" + "="*20)
        print("=== Weather CLI ===")
        print("="*20)
        print("1. Search weather by city")
        print("2. Add city to favourites")
        print("3. List favourite cities")
        print("4. Update favourites (remove/add)")
        print("5. Exit")
    
    def get_user_input(self, prompt: str) -> str:
        """Get user input with validation.
        
        Args:
            prompt: Prompt message to display
            
        Returns:
            User input string
        """
        try:
            user_input = input(prompt).strip()
            return user_input
        except KeyboardInterrupt:
            print("\nGoodbye!")
            sys.exit(0)
    
    def search_weather(self) -> None:
        """Search and display weather for a city."""
        city_name = self.get_user_input("Enter city name: ")
        
        if not city_name:
            print("City name cannot be empty.")
            return
        
        state_input = self.get_user_input("Enter state (optional, press Enter to skip): ")
        state = None
        if state_input:
            # Normalize state (handles both "NJ" and "New Jersey")
            state = StateNormalizer.normalize_state(state_input)
        
        if state:
            search_query = f"{city_name}, {state}"
        else:
            search_query = city_name
        
        print(f"Searching weather for '{search_query}'...")
        weather_data = self.weather_api.get_weather(city_name, state)
        
        if weather_data:
            formatted_weather = self.formatter.format_weather_data(weather_data)
            print(formatted_weather)
    
    def add_to_favourites(self) -> None:
        """Add a city to favourites after verifying it exists."""
        city_name = self.get_user_input("Enter city name to add to favourites: ")
        
        if not city_name:
            print("City name cannot be empty.")
            return
        
        state_input = self.get_user_input("Enter state (optional, press Enter to skip): ")
        state = None
        if state_input:
            # Normalize state (handles both "NJ" and "New Jersey")
            state = StateNormalizer.normalize_state(state_input)
        
        # Verify the city exists by fetching its weather
        if state:
            verify_query = f"{city_name}, {state}"
        else:
            verify_query = city_name
        print(f"Verifying city '{verify_query}'...")
        weather_data = self.weather_api.get_weather(city_name, state)
        
        if weather_data:
            # Store as "City, State" or just "City" if no state
            actual_city_name = weather_data['name']
            if state:
                # Store with normalized state (full name)
                stored_name = f"{actual_city_name}, {state}"
            else:
                stored_name = actual_city_name
            self.favourites_manager.add_favourite(stored_name)
        else:
            print("Cannot add city to favourites - city not found or API error.")
    
    def list_favourites(self) -> None:
        """Display all favourite cities with their current weather."""
        favourites = self.favourites_manager.get_favourites()
        
        if not favourites:
            print("No favourite cities yet. Add some using option 2!")
            return
        
        print(f"\nYour Favourite Cities ({len(favourites)}/3):")
        print("-" * 40)
        
        for i, city_entry in enumerate(favourites, 1):
            print(f"\n{i}. {city_entry}")
            # Parse city and state from stored format "City, State" or just "City"
            if ", " in city_entry:
                city_parts = city_entry.split(", ", 1)
                city_name = city_parts[0]
                state = city_parts[1]
            else:
                city_name = city_entry
                state = None
            
            weather_data = self.weather_api.get_weather(city_name, state)
            
            if weather_data:
                formatted_weather = self.formatter.format_weather_data(weather_data, city_entry)
                # Remove the header line since we already show the city name
                weather_lines = formatted_weather.split('\n')[2:]
                print('\n'.join(weather_lines))
            else:
                print("   Unable to fetch current weather data.")
    
    def update_favourites(self) -> None:
        """Remove a city from favourites and optionally add a new one."""
        favourites = self.favourites_manager.get_favourites()
        
        if not favourites:
            print("No favourite cities to remove.")
            return
        
        print("\nCurrent favourites:")
        for i, city in enumerate(favourites, 1):
            print(f"{i}. {city}")
        
        try:
            choice = input("\nEnter number of city to remove (or 'cancel' to go back): ").strip()
            
            if choice.lower() == 'cancel':
                return
            
            city_index = int(choice) - 1
            if 0 <= city_index < len(favourites):
                city_to_remove = favourites[city_index]
                self.favourites_manager.remove_favourite(city_to_remove)
                
                # Ask if they want to add a new city
                add_new = input("Would you like to add a new city? (y/n): ").strip().lower()
                if add_new in ['y', 'yes']:
                    self.add_to_favourites()
            else:
                print("Invalid selection.")
                
        except ValueError:
            print("Please enter a valid number.")
    
    def run(self) -> None:
        """Run the main application loop."""
        print("Welcome to Weather CLI!")
        print("Make sure you have set the OPENWEATHER_API_KEY environment variable.")
        
        while True:
            self.display_menu()
            choice = self.get_user_input("Choose an option (1-5): ")
            
            if choice == '1':
                self.search_weather()
            elif choice == '2':
                self.add_to_favourites()
            elif choice == '3':
                self.list_favourites()
            elif choice == '4':
                self.update_favourites()
            elif choice == '5':
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")


def main():
    """Entry point of the application."""
    app = WeatherCLI()
    app.run()


if __name__ == "__main__":
    main()