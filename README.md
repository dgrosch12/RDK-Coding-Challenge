# Python CLI Applications

This repository contains two Python command-line applications developed for coding assessments:

1. **Weather CLI** - A weather application using the OpenWeather API
2. **Median Calculator** - A statistical calculator with manual sorting implementation

---

## Table of Contents

- [Repository Contents](#repository-contents)
- [Prerequisites](#prerequisites)
- [Application 1: Weather CLI](#application-1-weather-cli)
- [Application 2: Median Calculator](#application-2-median-calculator)

---

## Repository Contents

```
.
├── weather_cli.py      # Weather CLI application
├── median.py           # Median calculator with manual sorting
├── requirements.txt    # Dependencies (none required - standard library only)
└── README.md          # This file
```

---

## Prerequisites

- **Python 3.6 or higher**
- **Internet connection** (for Weather CLI only)
- **No external dependencies required** - both applications use Python standard library only

---

## Application 1: Weather CLI

A command-line application that fetches real-time weather data from OpenWeather API and manages a list of favorite cities.

### Features

- Search current weather by city name (with optional state)
- Add up to 3 cities to favorites list
- View all favorite cities with live weather updates
- Update favorites (remove/add cities)
- State name normalization (accepts both "NJ" and "New Jersey")
- Comprehensive error handling

### Weather Information Displayed

For each city:
- City name and country code
- Weather description
- Current temperature (°C)
- "Feels like" temperature (°C)
- Humidity percentage

### Setup Instructions

#### 1. Get an OpenWeather API Key

1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Create a free account
3. Generate an API key from your account dashboard


#### 2. Set Environment Variable

**Windows (Command Prompt):**
```cmd
set OPENWEATHER_API_KEY=your_api_key_here
```

**Windows (PowerShell - Persistent):**
```powershell
[Environment]::SetEnvironmentVariable("OPENWEATHER_API_KEY", "your_api_key_here", "User")
```
*Note: Restart your terminal after setting for changes to take effect*

**macOS/Linux (Terminal):**
```bash
export OPENWEATHER_API_KEY=your_api_key_here
```

**macOS/Linux (Persistent - add to ~/.bashrc or ~/.zshrc):**
```bash
echo 'export OPENWEATHER_API_KEY=your_api_key_here' >> ~/.bashrc
source ~/.bashrc
```

### Running the Weather CLI

```bash
python weather_cli.py
```

### Usage Guide

When you run the application, you'll see the following menu:

```
=== Weather CLI ===
1. Search weather by city
2. Add city to favourites
3. List favourite cities
4. Update favourites (remove/add)
5. Exit
```

#### Option 1: Search Weather by City
- Enter a city name (e.g., "London", "Tokyo", "New York")
- Optionally enter a state (e.g., "NJ", "New Jersey", "California", "CA")
- View current weather details

#### Option 2: Add City to Favourites
- Enter city name and optional state
- Application verifies the city exists before adding
- Maximum 3 favorite cities allowed

#### Option 3: List Favourite Cities
- Displays all saved favorite cities
- Shows current weather for each city

#### Option 4: Update Favourites
- Select a city to remove by number
- Optionally add a new city to replace it

#### Option 5: Exit
- Exits the application
- **Note**: Favorites are stored in-memory only and will be lost

### Example Usage Session

```
Choose an option (1-5): 1
Enter city name: Newark
Enter state (optional, press Enter to skip): NJ

Searching weather for 'Newark, New Jersey'...

--- Weather for Newark, US ---
Description: Clear Sky
Temperature: 18.5°C
Feels like: 17.2°C
Humidity: 65%
```

### Error Handling

The application handles:
- **Invalid API Key**: Clear message to check your API key setup
- **City Not Found**: Informs when a city name isn't recognized
- **Network Issues**: Handles timeouts and connection errors
- **Full Favourites**: Prevents adding more than 3 cities
- **Duplicate Favourites**: Prevents adding the same city twice

### Code Structure

- **WeatherAPI**: Handles OpenWeather API interactions
- **FavouritesManager**: Manages the favorites list (max 3 cities)
- **WeatherFormatter**: Formats weather data for display
- **StateNormalizer**: Converts between state names and abbreviations
- **WeatherCLI**: Main application logic and user interface

### Limitations

- Favorites are stored in-memory only (lost when app closes)
- Maximum 3 favorite cities
- Requires active internet connection
- API rate limits: 60 calls/minute (free tier)

### Troubleshooting

**"OPENWEATHER_API_KEY environment variable not set"**
- Set the environment variable as described above
- Restart your terminal/command prompt
- Verify: `echo %OPENWEATHER_API_KEY%` (Windows) or `echo $OPENWEATHER_API_KEY` (macOS/Linux)

**"Invalid API key"**
- Verify your API key is correct (copy-paste from OpenWeather dashboard)
- Ensure your OpenWeather account is activated
- Wait a few minutes - new API keys need time to activate

**"City not found"**
- Check spelling of the city name
- Try including the state for US cities
- Some small cities may not be in the OpenWeather database

**Network connection errors**
- Check your internet connection
- Verify you can access https://api.openweathermap.org
- Check firewall/proxy settings

---

## Application 2: Median Calculator

A Python program that calculates the median of a list of numbers using a manually implemented bubble sort algorithm (no built-in sorting functions).

### Features

- **Manual Bubble Sort Algorithm**: Implements sorting from scratch
- **Accurate Median Calculation**:
  - Odd-length lists: Returns middle value
  - Even-length lists: Returns average of two middle values
- **Interactive Menu**:
  - Run predefined test cases
  - Enter custom numbers
  - Loop until exit
- **Input Validation**: Handles invalid and non-numeric inputs

### How It Works

1. **Sorting**: Uses bubble sort algorithm to sort numbers in ascending order
2. **Median Calculation**:
   - For lists with odd length (e.g., [1, 2, 3]): Returns middle element (2)
   - For lists with even length (e.g., [1, 2, 3, 4]): Returns average of middle two elements ((2+3)/2 = 2.5)

### Running the Median Calculator

```bash
python median.py
```

### Usage Guide

When you run the application, you'll see this menu:

```
========================================
  MEDIAN CALCULATOR
========================================
1. Use predefined test cases
2. Enter my own numbers
3. Exit
========================================
```

#### Option 1: Use Predefined Test Cases

Runs the program with built-in test cases:
- **Test 1**: Odd-length list `[3, 1, 4, 2, 5]` → Median: 3
- **Test 2**: Even-length list `[10, 2, 8, 4]` → Median: 6.0

#### Option 2: Enter Your Own Numbers

- Enter numbers separated by commas
- Supports both integers and floats
- Examples:
  - `1, 2, 3, 4, 5`
  - `10.5, 3.2, 7.8, 1.1`
  - `100, 200, 300`

#### Option 3: Exit

Exits the program gracefully.

### Example Usage Session

```
========================================
  MEDIAN CALCULATOR
========================================
1. Use predefined test cases
2. Enter my own numbers
3. Exit
========================================
Enter your choice (1-3): 1

--- Running Predefined Test Cases ---

Input: [3, 1, 4, 2, 5]
Median: 3

Input: [10, 2, 8, 4]
Median: 6.0

========================================
  MEDIAN CALCULATOR
========================================
1. Use predefined test cases
2. Enter my own numbers
3. Exit
========================================
Enter your choice (1-3): 2

--- Enter Your Own Numbers ---

Enter numbers separated by commas (e.g., 1, 2, 3.5, 4): 15, 3, 9, 21, 7

Input: [15, 3, 9, 21, 7]
Median: 9

========================================
  MEDIAN CALCULATOR
========================================
1. Use predefined test cases
2. Enter my own numbers
3. Exit
========================================
Enter your choice (1-3): 3

Thank you for using the Median Calculator. Goodbye!
```

### Input Validation

The program validates user input:

**Valid inputs:**
- `1, 2, 3, 4, 5` ✓
- `10.5, 20.3, 15.7` ✓
- `100` ✓ (single number)

**Invalid inputs:**
- `abc, def` ✗ (non-numeric)
- ` ` ✗ (empty input)
- `1, 2, three` ✗ (mixed valid/invalid)

**Error handling:**
```
Enter numbers separated by commas: 1, 2, abc
Error: Invalid input. Please enter only numeric values separated by commas.

Enter numbers separated by commas:
Error: Please enter at least one number.
```

### Code Structure

The program contains the following functions:

- **`sort(numbers)`**: Implements bubble sort algorithm (in-place sorting)
- **`sortAndFindMedian(numbers)`**: Sorts the list and calculates median
- **`run_predefined_tests()`**: Executes predefined test cases
- **`run_custom_input()`**: Handles user input with validation
- **`display_menu()`**: Shows the main menu
- **`main()`**: Main application loop

### Algorithm Details

**Bubble Sort Implementation:**
```
For each element in the list:
    Compare adjacent elements
    Swap if they're in wrong order (larger before smaller)
    Repeat until list is sorted
```

**Median Calculation Logic:**
```
If list length is even:
    median = (list[n/2 - 1] + list[n/2]) / 2
Else (odd length):
    median = list[n/2]
```

### Technical Notes

- **No built-in sorting**: Uses manual bubble sort implementation only
- **In-place sorting**: The `sort()` function modifies the list directly
- **Type handling**: Automatically converts whole numbers (e.g., 5.0 → 5) for cleaner display
- **Time complexity**: O(n²) due to bubble sort (acceptable for educational purposes)

---

## License

These applications were created for educational and coding assessment purposes.

## Contributing

These are assessment projects. Feedback and suggestions are welcome but modifications are limited to assessment requirements.

---

## Quick Reference

| Task | Command |
|------|---------|
| Run Weather CLI | `python weather_cli.py` |
| Run Median Calculator | `python median.py` |
| Check Python version | `python --version` |
| Verify API key (Windows) | `echo %OPENWEATHER_API_KEY%` |
| Verify API key (macOS/Linux) | `echo $OPENWEATHER_API_KEY` |

---

**Last Updated**: December 2025
