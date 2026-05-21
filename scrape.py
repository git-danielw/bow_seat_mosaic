import requests, os
from dotenv import load_dotenv

load_dotenv()

PEXELS_API_KEY = os.getenv("PEXELS_API_KEY")

# these queries were designed to encompass more colors to allow better mosaic scanning
queries = [
  "healthy coral reef underwater",
  "mangrove forest green coastline",
  "clear shallow lagoon water",
  "seagrass meadow ocean floor",
  "tropical island reef aerial",

  "colorful reef fish school",
  "orange clownfish anemone",
  "bright coral closeup",
  "sunset over mangrove coast",
  "sea turtle swimming clear water",
  
  "bleached white coral reef",
  "dead coral rubble shallow water",
  "empty ocean floor barren",
  "coral skeleton close up",
  "dry cracked coastal mudflat",
  
  "shrimp farm pond aerial",
  "muddy coastline erosion",
  "polluted water runoff ocean",
  "cleared mangrove area coastal",
  "sediment plume reef water",
  
  "cyclone storm surge coast",
  "flooded village coastal area",
  "rough sea dark storm clouds",
  "eroded shoreline empty beach",
  
  "family walking coastline trees",
  "community planting saplings mud",
  "scientist working underwater coral",
  "fisherman boat clear water",
  "children holding plant seedling",
  
  "healthy coral versus dead coral",
  "forest versus cleared land coast",
  "protected bay clear water",
  "overfished empty ocean",
  "coral nursery underwater rope",
  "mangrove sapling growing mud",
  "new growth on coral fragment",
  "fish returning to reef",
  "restored coastline green trees",

  "deep ocean blue water",
  "underwater sun rays reef",
  "open ocean horizon calm",
  "coral reef from above",
  "tide pool rocky shore",
  
  "pink coral reef detail",
  "purple sea fan underwater",
  "jellyfish drifting blue water",
  "sunset reflecting calm sea",
  "anemone tentacles",
  
  "golden hour coastline trees",
  "yellow fish reef",
  "sand beach meeting water",
  "sunlight through water surface",
  "dry grass coastal dune",
  
  "bare tree roots muddy water",
  "cracked earth dry pond bed",
  "foam on shoreline waves",
  "net fishing boat empty water",
  "concrete wall against sea",
  
  "grey sky empty beach",
  "abandoned boat muddy shore",
  "industrial coast grey water",
  "plastic waste on shoreline",
  "dead tree standing water",
  
  "moonlight over calm ocean",
  "dark stormy sea horizon",
  "night reef dark water",
  "campfire on beach night",
  
  "footprints along empty beach",
  "market fish display coastal",
  "boat wake blue water",
  "hands holding wet sand",
  "village near water edge",
  
  "tree line against sky",
  "roots tangled in earth",
  "one tree standing cleared land",
  "seedling shadow on soil",
  "ripple circles water surface",
  
  "rain falling on ocean",
  "mist over coastal forest",
  "calm water at dawn",
  "wind blowing palm trees coast",
  "wave crashing reef edge"
]
os.makedirs("img", exist_ok=True)

for q in queries:
    print(f"downloading query '{q}'")
    folder_name = q.replace(" ", "_")
    os.makedirs(f"img/{folder_name}", exist_ok=True)
    resp = requests.get("https://api.pexels.com/v1/search",
                        headers={"Authorization": PEXELS_API_KEY},
                        params={"query": q, "per_page": 50})
    for photo in resp.json()["photos"]:
        url = photo["src"]["medium"]
        img_data = requests.get(url).content
        filename = f"img/{folder_name}/{photo['id']}.jpg"
        with open(filename, "wb") as f:
            f.write(img_data)