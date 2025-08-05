import ephem
import random
from datetime import datetime

# 🔴 Planet-based Color Mapping
planet_colors = {
    'Sun': 'Golden',
    'Moon': 'Silver',
    'Mars': 'Red',
    'Mercury': 'Green',
    'Jupiter': 'Yellow',
    'Venus': 'Pink',
    'Saturn': 'Black',
    'Uranus': 'Sky Blue',
    'Neptune': 'Sea Green',
    'Pluto': 'Maroon'
}

# 🔵 Zodiac Info: Includes planet, element, traits
zodiac_info = {
    'Aries':     {'range': 'March 21 – April 19',     'planet': 'Mars',     'element': 'Fire',   'traits': 'Energetic, courageous, confident'},
    'Taurus':    {'range': 'April 20 – May 20',       'planet': 'Venus',    'element': 'Earth',  'traits': 'Reliable, patient, practical'},
    'Gemini':    {'range': 'May 21 – June 20',        'planet': 'Mercury',  'element': 'Air',    'traits': 'Curious, adaptable, witty'},
    'Cancer':    {'range': 'June 21 – July 22',       'planet': 'Moon',     'element': 'Water',  'traits': 'Emotional, caring, intuitive'},
    'Leo':       {'range': 'July 23 – August 22',     'planet': 'Sun',      'element': 'Fire',   'traits': 'Confident, ambitious, loyal'},
    'Virgo':     {'range': 'August 23 – September 22','planet': 'Mercury',  'element': 'Earth',  'traits': 'Analytical, reliable, modest'},
    'Libra':     {'range': 'September 23 – October 22','planet': 'Venus',   'element': 'Air',    'traits': 'Charming, fair, diplomatic'},
    'Scorpio':   {'range': 'October 23 – November 21','planet': 'Pluto',    'element': 'Water',  'traits': 'Intense, brave, passionate'},
    'Sagittarius': {'range': 'November 22 – December 21','planet': 'Jupiter','element': 'Fire',  'traits': 'Optimistic, independent, honest'},
    'Capricorn': {'range': 'December 22 – January 19','planet': 'Saturn',   'element': 'Earth',  'traits': 'Disciplined, responsible, wise'},
    'Aquarius':  {'range': 'January 20 – February 18','planet': 'Uranus',   'element': 'Air',    'traits': 'Innovative, humanitarian, original'},
    'Pisces':    {'range': 'February 19 – March 20',  'planet': 'Neptune',  'element': 'Water',  'traits': 'Compassionate, artistic, intuitive'}
}

# 🌞 Sun Sign Calculator
def get_zodiac_sign(day, month):
    if (month == 3 and day >= 21) or (month == 4 and day <= 19): return 'Aries'
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20): return 'Taurus'
    elif (month == 5 and day >= 21) or (month == 6 and day <= 20): return 'Gemini'
    elif (month == 6 and day >= 21) or (month == 7 and day <= 22): return 'Cancer'
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22): return 'Leo'
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22): return 'Virgo'
    elif (month == 9 and day >= 23) or (month == 10 and day <= 22): return 'Libra'
    elif (month == 10 and day >= 23) or (month == 11 and day <= 21): return 'Scorpio'
    elif (month == 11 and day >= 22) or (month == 12 and day <= 21): return 'Sagittarius'
    elif (month == 12 and day >= 22) or (month == 1 and day <= 19): return 'Capricorn'
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18): return 'Aquarius'
    elif (month == 2 and day >= 19) or (month == 3 and day <= 20): return 'Pisces'

# 🌕 Moon Phase Calculator
def get_moon_phase(date_str):
    date_obj = ephem.Date(date_str)
    moon = ephem.Moon(date_obj)
    phase = moon.phase

    if phase < 1.6:
        return "New Moon 🌑"
    elif phase < 6.4:
        return "Waxing Crescent 🌒"
    elif phase < 8.6:
        return "First Quarter 🌓"
    elif phase < 13.8:
        return "Waxing Gibbous 🌔"
    elif phase < 15.8:
        return "Full Moon 🌕"
    elif phase < 21:
        return "Waning Gibbous 🌖"
    elif phase < 23.3:
        return "Last Quarter 🌗"
    else:
        return "Waning Crescent 🌘"
# 🌙 Moon Sign Calculator
def get_moon_sign(date_str):
    date_obj = ephem.Date(date_str)
    moon = ephem.Moon(date_obj)
    return ephem.constellation(moon)[1]  # Returns sign name

# 🔢 Lucky Number Calculator (Numerology)
def get_life_path_number(day, month, year):
    total = sum(map(int, str(day) + str(month) + str(year)))
    while total > 9:
        total = sum(map(int, str(total)))
    return total

# 📜 Random Daily Horoscope
def get_daily_horoscope():
    messages = [
        "Today brings positive energy 🌟.",
        "Be patient, something good is coming 💫.",
        "Trust your instincts 🧠.",
        "Focus on your goals 🎯.",
        "A new opportunity is on the horizon 🔭.",
        "Take time to relax today 🌿.",
        "You might reconnect with someone special 💌."
    ]
    return random.choice(messages)

# 🔮 Main Report Function
def astro_profile(name, birth_date):
    try:
        day, month, year = map(int, birth_date.split('-'))
    except ValueError:
        print("⚠ Invalid date format. Please use DD-MM-YYYY.")
        return

    # Basic Astrology Info
    sign = get_zodiac_sign(day, month)
    info = zodiac_info[sign]
    moon_sign = get_moon_sign(f'{year}/{month}/{day}')
    ruling_planet = info['planet']
    zodiac_range = info['range']
    element = info['element']
    traits = info['traits']

    # Calculations
    color = planet_colors.get(ruling_planet, "Unknown")
    lucky_number = get_life_path_number(day, month, year)
    moon_phase = get_moon_phase(f'{year}/{month}/{day}')
    horoscope = get_daily_horoscope()
    print(f"\n🤝 Hello {name} !Welcome to your astrology report:")

    # Final Output
    print(f"📅 Birthdate: {birth_date}")
    print(f"♈ Sun Sign: {sign}")
    print(f"📆 Date Range: {zodiac_range}")
    print(f"💫 Ruling Planet: {ruling_planet}")
    print(f"🌬 Element: {element}")
    print(f"🧠 Personality Traits: {traits}")
    print(f"🌛 Moon Sign: {moon_sign}")
    print(f"🌙 Moon Phase: {moon_phase}")
    print(f"🎨 Lucky Color (based on {ruling_planet}): {color}")
    print(f"🔢 Lucky Number (numerology): {lucky_number}")
    print(f"📜 Horoscope: {horoscope}")

# 🚀 Entry Point
if __name__ == "__main__":
    name = input("Enter your name: ")
    birth_date = input("Enter your birth date (DD-MM-YYYY): ")
    astro_profile(name, birth_date)