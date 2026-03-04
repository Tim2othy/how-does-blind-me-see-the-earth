import numpy as np
import matplotlib.pyplot as plt

# Set resolution
lat_step = 6
lon_step = 6
latitudes = np.arange(-90, 90 + lat_step, lat_step)
longitudes = np.arange(-180, 180 + lon_step, lon_step)

# Initialize probability grid
land_probs = np.full((len(latitudes), len(longitudes)), np.nan)

# Shuffle coordinates for random sampling
coords = [(i, j) for i in range(len(latitudes)) for j in range(len(longitudes))]
np.random.shuffle(coords)

print("Respond with a number from 9 (100% land) to 1 (0% land) for each coordinate.")
print("Remember Longitude is East-West and Latitude is North-South.")

for idx, (i, j) in enumerate(coords):
    lat = latitudes[i]
    lon = longitudes[j]
    while True:
        resp = input(f"{idx+1}/{len(coords)}: {lon}° long, {lat}° lat")
        if resp.isdigit() and 1 <= int(resp) <= 9:
            prob = (int(resp) - 1) / 8.0
            land_probs[i, j] = prob
            break
        else:
            print("Please enter a number from 1 to 9.")

print("All coordinates sampled. Generating image...")

plt.figure(figsize=(10, 5))
plt.imshow(land_probs, origin='lower', extent=[-180, 180, -90, 90], cmap='ocean', vmin=0, vmax=1)
plt.colorbar(label='Land Probability')
plt.xlabel('Longitude (°)')
plt.ylabel('Latitude (°)')
plt.title('Your World Map')
plt.savefig('your_world_map.png')
plt.show()
