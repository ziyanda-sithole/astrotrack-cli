class AstroProcessor:
    """Cleans and formats raw NASA NEO data."""

    @staticmethod
    def process_neos(raw_data):
        # Extract the asteroid dictionary from the payload
        neo_dict = raw_data.get("near_earth_objects", {})
        processed_list = []

        # The API groups asteroids by date, so we loop through the dates
        for date, asteroids in neo_dict.items():
            for asteroid in asteroids:
                # 1. Safely extract top-level data
                name = asteroid.get("name", "Unknown")
                hazardous = asteroid.get("is_potentially_hazardous_asteroid", False)
                
                # 2. Dig into nested dictionaries for diameter and distance
                estimated_diameter = asteroid.get("estimated_diameter", {})
                diameter_km = estimated_diameter.get("kilometers", {}).get("estimated_diameter_max", 0)
                
                close_approach = asteroid.get("close_approach_data", [{}])[0]
                distance_km = close_approach.get("miss_distance", {}).get("kilometers", 0)
                
                # 3. Append a clean dictionary to our list
                processed_list.append({
                    "Date": date,
                    "Name": name,
                    "Diameter (km)": round(float(diameter_km), 2),
                    "Miss Distance (km)": round(float(distance_km), 2),
                    "Hazardous": hazardous
                })

        # Sort the list by Miss Distance (closest objects first)
        processed_list.sort(key=lambda x: x["Miss Distance (km)"])
        
        return processed_list