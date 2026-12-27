import csv
import datetime
import json
import time
import urllib.parse
import urllib.request

CSV_FILE = "capitals_temps_2027.csv"
RANKING_FILE = "ranking_2027.csv"
TARGET_YEAR = 2027

CAPITALS = [
    ("Afghanistan", "Kabul", 34.5553, 69.2075),
    ("Albania", "Tirana", 41.3275, 19.8187),
    ("Algeria", "Algiers", 36.7538, 3.0588),
    ("Andorra", "Andorra la Vella", 42.5063, 1.5218),
    ("Angola", "Luanda", -8.8390, 13.2894),
    ("Antigua and Barbuda", "Saint John's", 17.1274, -61.8468),
    ("Argentina", "Buenos Aires", -34.6037, -58.3816),
    ("Armenia", "Yerevan", 40.1792, 44.4991),
    ("Australia", "Canberra", -35.2809, 149.1300),
    ("Austria", "Vienna", 48.2082, 16.3738),
    ("Azerbaijan", "Baku", 40.4093, 49.8671),
    ("Bahamas", "Nassau", 25.0443, -77.3504),
    ("Bahrain", "Manama", 26.2285, 50.5860),
    ("Bangladesh", "Dhaka", 23.8103, 90.4125),
    ("Barbados", "Bridgetown", 13.1132, -59.5988),
    ("Belarus", "Minsk", 53.9006, 27.5590),
    ("Belgium", "Brussels", 50.8503, 4.3517),
    ("Belize", "Belmopan", 17.2510, -88.7590),
    ("Benin", "Porto-Novo", 6.4969, 2.6289),
    ("Bhutan", "Thimphu", 27.4728, 89.6390),
    ("Bolivia", "Sucre", -19.0196, -65.2619),
    ("Bosnia and Herzegovina", "Sarajevo", 43.8563, 18.4131),
    ("Botswana", "Gaborone", -24.6282, 25.9231),
    ("Brazil", "Brasília", -15.7975, -47.8919),
    ("Brunei", "Bandar Seri Begawan", 4.9031, 114.9398),
    ("Bulgaria", "Sofia", 42.6977, 23.3219),
    ("Burkina Faso", "Ouagadougou", 12.3714, -1.5197),
    ("Burundi", "Gitega", -3.4271, 29.9246),
    ("Cabo Verde", "Praia", 14.9330, -23.5133),
    ("Cambodia", "Phnom Penh", 11.5564, 104.9282),
    ("Cameroon", "Yaoundé", 3.8480, 11.5021),
    ("Canada", "Ottawa", 45.4215, -75.6972),
    ("Central African Republic", "Bangui", 4.3947, 18.5582),
    ("Chad", "N'Djamena", 12.1348, 15.0557),
    ("Chile", "Santiago", -33.4489, -70.6693),
    ("China", "Beijing", 39.9042, 116.4074),
    ("Colombia", "Bogotá", 4.7110, -74.0721),
    ("Comoros", "Moroni", -11.7172, 43.2473),
    ("Congo (Democratic Republic)", "Kinshasa", -4.4419, 15.2663),
    ("Congo (Republic)", "Brazzaville", -4.2634, 15.2429),
    ("Costa Rica", "San José", 9.9281, -84.0907),
    ("Croatia", "Zagreb", 45.8150, 15.9819),
    ("Cuba", "Havana", 23.1136, -82.3666),
    ("Cyprus", "Nicosia", 35.1856, 33.3823),
    ("Czechia", "Prague", 50.0755, 14.4378),
    ("Denmark", "Copenhagen", 55.6761, 12.5683),
    ("Djibouti", "Djibouti", 11.5880, 43.1450),
    ("Dominica", "Roseau", 15.3092, -61.3794),
    ("Dominican Republic", "Santo Domingo", 18.4861, -69.9312),
    ("Ecuador", "Quito", -0.1807, -78.4678),
    ("Egypt", "Cairo", 30.0444, 31.2357),
    ("El Salvador", "San Salvador", 13.6929, -89.2182),
    ("Equatorial Guinea", "Malabo", 3.7504, 8.7371),
    ("Eritrea", "Asmara", 15.3229, 38.9251),
    ("Estonia", "Tallinn", 59.4370, 24.7536),
    ("Eswatini", "Mbabane", -26.3054, 31.1367),
    ("Ethiopia", "Addis Ababa", 9.0320, 38.7469),
    ("Fiji", "Suva", -18.1248, 178.4501),
    ("Finland", "Helsinki", 60.1699, 24.9384),
    ("France", "Paris", 48.8566, 2.3522),
    ("Gabon", "Libreville", 0.4162, 9.4673),
    ("Gambia", "Banjul", 13.4549, -16.5790),
    ("Georgia", "Tbilisi", 41.7151, 44.8271),
    ("Germany", "Berlin", 52.5200, 13.4050),
    ("Ghana", "Accra", 5.6037, -0.1870),
    ("Greece", "Athens", 37.9838, 23.7275),
    ("Greenland", "Nuuk", 64.1767, -51.7361),
    ("Grenada", "Saint George's", 12.0561, -61.7488),
    ("Guatemala", "Guatemala City", 14.6349, -90.5069),
    ("Guinea", "Conakry", 9.6412, -13.5784),
    ("Guinea-Bissau", "Bissau", 11.8817, -15.6178),
    ("Guyana", "Georgetown", 6.8013, -58.1551),
    ("Haiti", "Port-au-Prince", 18.5944, -72.3074),
    ("Honduras", "Tegucigalpa", 14.0723, -87.1921),
    ("Hungary", "Budapest", 47.4979, 19.0402),
    ("Iceland", "Reykjavík", 64.1466, -21.9426),
    ("India", "New Delhi", 28.6139, 77.2090),
    ("Indonesia", "Jakarta", -6.2088, 106.8456),
    ("Iran", "Tehran", 35.6892, 51.3890),
    ("Iraq", "Baghdad", 33.3152, 44.3661),
    ("Ireland", "Dublin", 53.3498, -6.2603),
    ("Israel", "Jerusalem", 31.7683, 35.2137),
    ("Italy", "Rome", 41.9028, 12.4964),
    ("Ivory Coast", "Yamoussoukro", 6.8276, -5.2893),
    ("Jamaica", "Kingston", 17.9714, -76.7920),
    ("Japan", "Tokyo", 35.6762, 139.6503),
    ("Jordan", "Amman", 31.9454, 35.9284),
    ("Kazakhstan", "Astana", 51.1694, 71.4491),
    ("Kenya", "Nairobi", -1.2921, 36.8219),
    ("Kiribati", "Tarawa", 1.3382, 173.0176),
    ("Kosovo", "Pristina", 42.6727, 21.1669),
    ("Kuwait", "Kuwait City", 29.3759, 47.9774),
    ("Kyrgyzstan", "Bishkek", 42.8746, 74.5698),
    ("Laos", "Vientiane", 17.9757, 102.6331),
    ("Latvia", "Riga", 56.9496, 24.1052),
    ("Lebanon", "Beirut", 33.8938, 35.5018),
    ("Lesotho", "Maseru", -29.3167, 27.4833),
    ("Liberia", "Monrovia", 6.3156, -10.8074),
    ("Libya", "Tripoli", 32.8872, 13.1913),
    ("Liechtenstein", "Vaduz", 47.1410, 9.5209),
    ("Lithuania", "Vilnius", 54.6872, 25.2797),
    ("Luxembourg", "Luxembourg", 49.6116, 6.1319),
    ("Madagascar", "Antananarivo", -18.8792, 47.5079),
    ("Malawi", "Lilongwe", -13.9626, 33.7741),
    ("Malaysia", "Kuala Lumpur", 3.1390, 101.6869),
    ("Maldives", "Malé", 4.1755, 73.5093),
    ("Mali", "Bamako", 12.6392, -8.0029),
    ("Malta", "Valletta", 35.8989, 14.5146),
    ("Marshall Islands", "Majuro", 7.1164, 171.1858),
    ("Mauritania", "Nouakchott", 18.0735, -15.9582),
    ("Mauritius", "Port Louis", -20.1609, 57.5012),
    ("Mexico", "Mexico City", 19.4326, -99.1332),
    ("Micronesia", "Palikir", 6.9248, 158.1610),
    ("Moldova", "Chișinău", 47.0105, 28.8638),
    ("Monaco", "Monaco", 43.7384, 7.4246),
    ("Mongolia", "Ulaanbaatar", 47.8864, 106.9057),
    ("Montenegro", "Podgorica", 42.4304, 19.2594),
    ("Morocco", "Rabat", 34.0209, -6.8416),
    ("Mozambique", "Maputo", -25.9692, 32.5732),
    ("Myanmar", "Naypyidaw", 19.7633, 96.0785),
    ("Namibia", "Windhoek", -22.5609, 17.0658),
    ("Nauru", "Yaren", -0.5477, 166.9209),
    ("Nepal", "Kathmandu", 27.7172, 85.3240),
    ("Netherlands", "Amsterdam", 52.3676, 4.9041),
    ("New Zealand", "Wellington", -41.2865, 174.7762),
    ("Nicaragua", "Managua", 12.1364, -86.2514),
    ("Niger", "Niamey", 13.5116, 2.1254),
    ("Nigeria", "Abuja", 9.0765, 7.3986),
    ("North Korea", "Pyongyang", 39.0392, 125.7625),
    ("North Macedonia", "Skopje", 41.9981, 21.4254),
    ("Norway", "Oslo", 59.9139, 10.7522),
    ("Oman", "Muscat", 23.5880, 58.3829),
    ("Pakistan", "Islamabad", 33.6844, 73.0479),
    ("Palau", "Ngerulmud", 7.5006, 134.6242),
    ("Palestine", "Ramallah", 31.9038, 35.2034),
    ("Panama", "Panama City", 8.9824, -79.5199),
    ("Papua New Guinea", "Port Moresby", -9.4438, 147.1803),
    ("Paraguay", "Asunción", -25.2637, -57.5759),
    ("Peru", "Lima", -12.0464, -77.0428),
    ("Philippines", "Manila", 14.5995, 120.9842),
    ("Poland", "Warsaw", 52.2297, 21.0122),
    ("Portugal", "Lisbon", 38.7223, -9.1393),
    ("Qatar", "Doha", 25.2854, 51.5310),
    ("Romania", "Bucharest", 44.4268, 26.1025),
    ("Russia", "Moscow", 55.7558, 37.6173),
    ("Rwanda", "Kigali", -1.9441, 30.0619),
    ("Saint Kitts and Nevis", "Basseterre", 17.3026, -62.7177),
    ("Saint Lucia", "Castries", 14.0101, -60.9875),
    ("Saint Vincent and the Grenadines", "Kingstown", 13.1600, -61.2248),
    ("Samoa", "Apia", -13.8507, -171.7514),
    ("San Marino", "San Marino", 43.9424, 12.4578),
    ("Sao Tome and Principe", "São Tomé", 0.3365, 6.7273),
    ("Saudi Arabia", "Riyadh", 24.7136, 46.6753),
    ("Senegal", "Dakar", 14.7167, -17.4677),
    ("Serbia", "Belgrade", 44.7866, 20.4489),
    ("Seychelles", "Victoria", -4.6191, 55.4513),
    ("Sierra Leone", "Freetown", 8.4657, -13.2317),
    ("Singapore", "Singapore", 1.3521, 103.8198),
    ("Slovakia", "Bratislava", 48.1486, 17.1077),
    ("Slovenia", "Ljubljana", 46.0569, 14.5058),
    ("Solomon Islands", "Honiara", -9.4456, 159.9729),
    ("Somalia", "Mogadishu", 2.0469, 45.3182),
    ("South Africa", "Pretoria", -25.7479, 28.2293),
    ("South Korea", "Seoul", 37.5665, 126.9780),
    ("South Sudan", "Juba", 4.8594, 31.5713),
    ("Spain", "Madrid", 40.4168, -3.7038),
    ("Sri Lanka", "Sri Jayawardenepura Kotte", 6.8941, 79.9025),
    ("Sudan", "Khartoum", 15.5007, 32.5599),
    ("Suriname", "Paramaribo", 5.8520, -55.2038),
    ("Sweden", "Stockholm", 59.3293, 18.0686),
    ("Switzerland", "Bern", 46.9480, 7.4474),
    ("Syria", "Damascus", 33.5138, 36.2765),
    ("Tajikistan", "Dushanbe", 38.5598, 68.7870),
    ("Tanzania", "Dodoma", -6.1630, 35.7516),
    ("Thailand", "Bangkok", 13.7563, 100.5018),
    ("Timor-Leste", "Dili", -8.5569, 125.5603),
    ("Togo", "Lomé", 6.1319, 1.2228),
    ("Tonga", "Nukuʻalofa", -21.1394, -175.2049),
    ("Trinidad and Tobago", "Port of Spain", 10.6549, -61.5019),
    ("Tunisia", "Tunis", 36.8065, 10.1815),
    ("Turkey", "Ankara", 39.9334, 32.8597),
    ("Turkmenistan", "Ashgabat", 37.9601, 58.3261),
    ("Tuvalu", "Funafuti", -8.5211, 179.1983),
    ("Uganda", "Kampala", 0.3476, 32.5825),
    ("Ukraine", "Kyiv", 50.4501, 30.5234),
    ("United Arab Emirates", "Abu Dhabi", 24.4539, 54.3773),
    ("United Kingdom", "London", 51.5072, -0.1276),
    ("United States", "Washington, D.C.", 38.9072, -77.0369),
    ("Uruguay", "Montevideo", -34.9011, -56.1645),
    ("Uzbekistan", "Tashkent", 41.2995, 69.2401),
    ("Vanuatu", "Port Vila", -17.7333, 168.3273),
    ("Vatican City", "Vatican City", 41.9029, 12.4534),
    ("Venezuela", "Caracas", 10.4806, -66.9036),
    ("Vietnam", "Hanoi", 21.0285, 105.8542),
    ("Yemen", "Sana'a", 15.3694, 44.1910),
    ("Zambia", "Lusaka", -15.3875, 28.3228),
    ("Zimbabwe", "Harare", -17.8252, 31.0335),
]

def fetch_yesterday_mean_c(lat, lon, target_date):
    params = urllib.parse.urlencode({
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_mean",
        "start_date": target_date,
        "end_date": target_date,
        "timezone": "UTC",
    })
    url = f"https://api.open-meteo.com/v1/forecast?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "CapitalsLogger/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    temps = data.get("daily", {}).get("temperature_2m_mean", [])
    return temps[0] if temps else None

def load_existing_rows(path):
    rows = []
    keys = set()
    try:
        with open(path, "r", newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                rows.append(row)
                keys.add((row["date"], row["country"], row["capital"]))
    except FileNotFoundError:
        pass
    return rows, keys

def build_year_ranking(rows, year):
    totals = {}
    for row in rows:
        if not row["date"].startswith(f"{year}-"):
            continue
        try:
            temp = float(row["temp_mean_c"])
        except (TypeError, ValueError):
            continue
        key = (row["country"], row["capital"])
        totals.setdefault(key, []).append(temp)

    ranking = []
    for (country, capital), temps in totals.items():
        avg_temp = sum(temps) / len(temps)
        ranking.append((country, capital, len(temps), round(avg_temp, 2)))

    ranking.sort(key=lambda item: item[3], reverse=True)
    return ranking

def main():
    today_utc = datetime.datetime.now(datetime.timezone.utc).date()
    yesterday = today_utc - datetime.timedelta(days=1)
    rows, existing = load_existing_rows(CSV_FILE)
    file_exists = len(rows) > 0

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["date", "country", "capital", "temp_mean_c"])

        if yesterday.year == TARGET_YEAR:
            target_str = yesterday.isoformat()
            for country, capital, lat, lon in CAPITALS:
                key = (target_str, country, capital)
                if key in existing:
                    continue
                try:
                    temp = fetch_yesterday_mean_c(lat, lon, target_str)
                    writer.writerow([target_str, country, capital, temp])
                    rows.append({
                        "date": target_str,
                        "country": country,
                        "capital": capital,
                        "temp_mean_c": "" if temp is None else str(temp),
                    })
                    print(f"{target_str} | {country} ({capital}): {temp} C")
                except Exception as exc:
                    print(f"Error for {country} ({capital}): {exc}")
                time.sleep(0.25)

    # Print and save the hottest-to-coldest ranking once 2027 ends (or on Jan 1, 2028+)
    if today_utc >= datetime.date(TARGET_YEAR + 1, 1, 1):
        ranking = build_year_ranking(rows, TARGET_YEAR)
        with open(RANKING_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["rank", "country", "capital", "days_logged", "avg_temp_c"])
            for idx, (country, capital, days, avg_temp) in enumerate(ranking, start=1):
                writer.writerow([idx, country, capital, days, avg_temp])

        print(f"\n=== {TARGET_YEAR} Hottest to Coldest Capitals ===")
        for idx, (country, capital, days, avg_temp) in enumerate(ranking, start=1):
            print(f"{idx}. {country} ({capital}): {avg_temp} C ({days} days)")

if __name__ == "__main__":
    main()
