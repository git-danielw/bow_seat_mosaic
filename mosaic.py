from PIL import Image, ImageOps
import numpy as np
import json, os, glob
from scipy.spatial import KDTree
import deepzoom

Image.MAX_IMAGE_PIXELS = None

TILE_SCALE = 120 # tiles along longest side
TILE_SIZE = 256 # pixel size of tiles

SOURCE_INFO = [
    {
        "filename": "artificial_coral.jpg",
        "title": "Artificial Reefs Hold the Shore",
        "url": "https://blog.nature.org/2018/03/09/field-test-grenada-lose-the-reef-lose-the-beach/",
        "description": "Coral reefs are the coasts' first line of defense against erosion and flooding in many reef-lined coastlines around the globe. A study published in the Journal of Environmental Management specifically demonstrates that the degradation of reefs in Grenville Bay, Grenada, is intrinsically linked to the coastal erosion and flooding that surrounding coastal communities have been grappling with for decades. In Grenville Bay, models show that the reefs control the shoreline, and as the reefs degraded over time, the beaches suffered as well. Analysis of Grenville Bay's coastline shows the shoreline retreated about 200 metres between 1951 and 2012.\n\nLocated on the eastern shores of Grenada, the predominantly fishing coastal communities of Grenville Bay, now facing severe coastal erosion and flooding, have their homes and critical infrastructure threatened, leading community members to build makeshift breakwaters of tires and driftwood along the shoreline, largely unsuccessfully.\n\nThe Nature Conservancy's At the Water's Edge project addresses these climate impacts by restoring coastal vegetation and installing artificial reef structures to attenuate wave energy, increasing the community's capacity to respond to climate change through strong community engagement.",
    },
    {
        "filename": "hope.jpg",
        "title": "Hope, Spelled in Coral",
        "url": "https://mapsplatform.google.com/resources/blog/more-than-a-map-how-sheba-r-is-rebuilding-hope-for-our-planets-coral-reefs/",
        "description": "The Sheba Hope Grows program launched in 2021 with the unveiling of HOPE Reef in Indonesia, forming part of one of the world's largest coral reef restoration programs in partnership with Mars Sustainable Solutions (MSS). Following the development and strong results from using the Mars-developed 'Reef Star' to aid coral reef restoration, the SHEBA brand wanted to share the success of the program with the world. \n\nThe reef, off the coast of Sulawesi in Indonesia's Spermonde Archipelago, was built using innovative structures known as Reef Stars and is a living billboard: satellite images of the site reveal the letters H-O-P-E spelled with regrown coral, designed to drive awareness as a symbol of how positive change below water can happen within our lifetime.\n\nThrough an immersive experience built with Google Maps Platform, any consumer can dive in to learn more about the program, explore reef sites, and learn more about partners, navigating on the map to various locations around the world. Since work began at Hope Reef in Indonesia, coral has increased from 2% to 70%, fish populations have increased by 300%, and there has been a 10% rise in the number of fish species.",
    },
    {
        "filename": "howe_islands_bleach.png",
        "title": "Howe Islands Bleaching",
        "url": "https://www.abc.net.au/news/2025-08-16/lord-howe-islands-most-southern-coral-reef-coral-bleaching/105579922",
        "description": "Coral bleaching has struck the world's southernmost barrier reef, in the Lord Howe Island marine park: a pristine crescent-shaped islet in the Pacific Ocean off the coast of Australia. While damage to coral caused by climate change in the country is usually linked to the Great Barrier Reef up north in the tropics, this marks the first time that heat stress has led to coral bleaching this far south. Lord Howe Island was named a UNESCO World Heritage Site in 1982 and contains the coral reef closest to a pole, with many species found nowhere else in the world.\n\nResearch found severe bleaching on the inshore lagoon reefs, where up to 95 percent of corals show signs of extensive bleaching. However, bleaching is highly variable across Lord Howe Island, with some areas in the lagoon not showing signs of bleaching and remaining healthy and vibrant, and corals on the outer reef and at deeper reef sites also remaining healthy. Scientists note that recovery for these southern, subtropical reefs from bleaching and stress events is extremely slow, and while bleaching temperatures may not always peak every year, ongoing heat stress occurs exactly when the reef needs its fastest recovery. This event serves as a stark warning that climate-driven coral bleaching is no longer confined to tropical waters alone.",
    },
    {
        "filename": "lizard_island_before_after.png",
        "title": "Lizard Island: Before and After the Heat",
        "url": "https://theconversation.com/new-drone-imagery-reveals-97-of-coral-dead-at-a-lizard-island-reef-after-last-summers-mass-bleaching-233325",
        "description": 'Last summer, the Great Barrier Reef suffered its worst mass coral bleaching event, and new data revealed the devastating damage the bleaching caused to a reef at Lizard Island. Scientists from Macquarie University, James Cook University, and GeoNadir first mapped the area around Lizard Island in March 2024 and repeated the survey, with their imagery revealing that at least 97% of the reef had died amid record-breaking sea surface temperatures. In March, CSIRO\'s George Roff documented North Point Reef at Lizard Island using drone imagery. Researchers replicated his imagery in June by also flying drones over the reef, then snorkelled over the area to observe the situation first-hand. The drones flew at an altitude of about 20 metres and collected imagery at set times, which was then joined into two large maps, one for March and one for June. The first map showed corals were bleached or "fluorescing," while the June map showed more than 97% of the same corals had died. Other aerial surveys confirm that almost one-third of the Great Barrier Reef experienced "very high" and "extreme" levels of coral bleaching that summer, making immediate action to prevent further coral deaths more urgent than ever.',
    },
    {
        "filename": "mangrove_shield.jpg",
        "title": "Mangroves: Nature's Cyclone Barrier",
        "url": "https://news.mongabay.com/2022/06/bangladeshi-coastal-communities-plant-mangroves-as-a-shield-against-cyclones/",
        "description": "Mangroves are natural barriers that protect shorelines from the wind and tidal surges of tropical cyclones, and they also help prevent land erosion by stabilizing sediments in their roots. The people of coastal Bangladesh, with an aim to reduce damage by tidal surges to communities and livelihoods, have started to plant mangrove trees along coastal dikes and embankments, which were built to keep seeping seawater from reaching coastal settlements. However, as cyclones have grown more severe under a changing climate, these alone are no longer suficient.\n\nAs a protection measure, the Bangladeshi government and several NGOs, with communities' participation, have initiated large-scale planting of mangrove trees along embankments to act as a natural shield against tidal surges. NGOs have provided initial financial and technical support to communities and are encouraging a self-reliant process of planting native mangrove species.\n\nThe government has also developed several strategic guidelines and plans, such as the National Adaptation Programme of Action (NAPA) and Bangladesh Climate Change Strategy and Action Plan (BCCSAP), which recommend mangrove planting along the coast as a priority adaptation tool to cope with the impacts of climate change.",
    },
    {
        "filename": "mangrove_thailand.png",
        "title": "The Village That Saved Its Mangroves",
        "url": "https://www.equatorinitiative.org/wp-content/uploads/2017/05/case_1348164059.pdf",
        "description": "In the coastal village of Pred Nai, Trat Province, Thailand, which is home to one of the last remaining mangrove forests in the country, local communities fought back against decades of destructive commercial logging and intensive shrimp farming that had devastated 1,920 hectares of vital coastal mangrove ecosystem. Beginning in 1985, a core group of ten villagers successfully halted commercial logging, destroyed gates blocking seawater flow, and blockaded access roads to prevent further destruction. By 1993, now formalized as the Pred Nai Mangrove Conservation and Development Group, the initiative began implementing sustainable forest management practices. These practices included tree planting in degraded areas, forest patrols, and regulated crab harvesting, restoring both the ecological health of the mangroves and the livelihoods of the community's poorest members, with crab harvest yields nearly doubling between 1998 and 2004.",
    },
]

info_lookup = {entry["filename"]: entry for entry in SOURCE_INFO}

main_img = Image.open("coral.jpg").convert("RGB")
img_pixels = np.array(main_img)
w, h = main_img.size

new_w, new_h = tuple(
    (np.array(main_img.size) * TILE_SIZE * TILE_SCALE // max(w, h)).tolist()
)
tile_x = new_w // TILE_SIZE
tile_y = new_h // TILE_SIZE
print(f"TILE_SIZE = {TILE_SIZE}, grid = {tile_x} * {tile_y}, mosaic = {new_w} * {new_h}")

print("loading img tiles...")
tile_data = []
for f in glob.glob("img/*/*.jpg"):
    try:
        img = ImageOps.fit(
            Image.open(f).convert("RGB"), (500, 500), centering=(0.5, 0.5)
        )
        avg = tuple(np.array(img.resize((10, 10))).mean(axis=(0, 1)).astype(int))
        tile_data.append((avg, f, img))
    except:
        continue
print(f"  {len(tile_data)} img tiles loaded")

color_tree = KDTree(np.array([t[0] for t in tile_data]))

print("loading source_img tiles...")
source_files = (
    glob.glob("source_img/*.jpg")
    + glob.glob("source_img/*.jpeg")
    + glob.glob("source_img/*.png")
)
source_data = []
for f in source_files:
    try:
        img = ImageOps.fit(
            Image.open(f).convert("RGB"), (500, 500), centering=(0.5, 0.5)
        )
        avg = tuple(np.array(img.resize((10, 10))).mean(axis=(0, 1)).astype(int))
        source_data.append((avg, f, img))
    except:
        continue
print(f"  {len(source_data)} source_img tiles loaded")

print("pre-computing grid cell colors...")
grid_positions = [(x, y) for y in range(tile_y) for x in range(tile_x)]
grid_colors = {
    (x, y): tuple(img_pixels[h * y // tile_y, w * x // tile_x])
    for (x, y) in grid_positions
}

print("placing source_img tiles...")
grid_color_arr = np.array([grid_colors[pos] for pos in grid_positions])
grid_color_tree = KDTree(grid_color_arr)
occupied = set()
reserved = {}

for avg, filepath, pil_img in source_data:
    k = min(len(grid_positions), max(100, len(occupied) + 50))
    _, indices = grid_color_tree.query(avg, k=k)
    for idx in np.atleast_1d(indices):
        cell = grid_positions[idx]
        if cell not in occupied:
            occupied.add(cell)
            reserved[cell] = (avg, filepath, pil_img)
            print(f"  placed {os.path.basename(filepath)} -> cell {cell}")
            break

print("building mosaic...")
mosaic = Image.new("RGB", (new_w, new_h))
tile_map = []

for i, (x, y) in enumerate(grid_positions):
    if i % 500 == 0:
        print(f"  {i}/{len(grid_positions)} tiles placed...", end="\r")

    px, py = x * TILE_SIZE, y * TILE_SIZE
    cell = (x, y)

    if cell in reserved:
        avg, filepath, pil_img = reserved[cell]
        mosaic.paste(pil_img.resize((TILE_SIZE, TILE_SIZE)), (px, py))

        filename = os.path.basename(filepath)
        meta = info_lookup.get(filename, {})

        tile_map.append(
            {
                "grid_x": x,
                "grid_y": y,
                "pixel_x": px,
                "pixel_y": py,
                "source_image": filepath.replace("\\", "/"),
                "title": meta.get("title", filename),
                "description": meta.get("description", ""),
                "url": meta.get("url", ""),
            }
        )
    else:
        target_color = grid_colors[cell]
        _, best_idx = color_tree.query(target_color)
        mosaic.paste(tile_data[best_idx][2].resize((TILE_SIZE, TILE_SIZE)), (px, py))

print(f"\n\ndone: {len(tile_map)} source_img tiles placed")

print("saving mosaic.jpg...")
mosaic.save("mosaic/mosaic.jpg", quality=100) # removed this from the final repo because github has a 100mb file limit

print("saving tile_map.json...")
with open("mosaic/tile_map.json", "w") as f:
    json.dump(
        {
            "tile_size": TILE_SIZE,
            "mosaic_w": new_w,
            "mosaic_h": new_h,
            "tiles": tile_map,
        },
        f,
        indent=2,
    )

print("making dzi file...")
creator = deepzoom.ImageCreator(tile_size=512, tile_overlap=1, tile_format="jpg")
creator.create("mosaic/mosaic.jpg", "mosaic/mosaic.dzi")

print("done!")
