# Import NumPy for numerical calculations.
import numpy as np

# Import Matplotlib for data visualization.
import matplotlib.pyplot as plt

# Store sample data for 15 subscribers across 5 time slots.
ES = np.array([
    [34, 45, 25, 56, 59],
    [20, 46, 35, 60, 53],
    [28, 49, 58, 42, 34],
    [21, 41, 59, 23, 25],
    [23, 29, 52, 43, 58],
    [24, 43, 60, 50, 60],
    [30, 20, 40, 27, 29],
    [37, 38, 27, 39, 54],
    [57, 49, 31, 24, 35],
    [34, 36, 35, 60, 51],
    [23, 54, 57, 34, 24],
    [60, 32, 34, 36, 54],
    [47, 24, 60, 51, 56],
    [34, 48, 36, 60, 28],
    [45, 53, 43, 46, 20]
])

# Display the complete dataset.
print(ES)
print("--------------")

# Select the first 11 subscribers.
first = ES[0:11]

# Calculate the average for each time slot.
Mean_ES = np.mean(first, axis=0)
print("mean hours =", Mean_ES)
print("--------------")

# Calculate total values for each time slot.
sum_ES = np.sum(ES, axis=0)
print("total hours =", sum_ES)
print("--------------")

# Select subscribers 2 through 6 by row position.
sum_twotofive = ES[1:6]
print(sum_twotofive)
print("--------------")

# Calculate the total of the selected rows.
sum_EStwotofive = np.sum(sum_twotofive)
print("total 2 to 5 =", sum_EStwotofive)
print("--------------")

# Calculate the total for each time slot again.
sum_ES = np.sum(ES, axis=0)
print("total hours =", sum_ES)

# Find the index of the largest time-slot total.
ES_index = np.argmax(sum_ES)
print(f"The Highest hour is {ES_index + 1}")
print("--------------")

# Select the third column of the dataset.
hour_three = ES[:, 2]

# Find values greater than 30 in the third column.
high_ES = np.where(hour_three > 30)
print(f"Usage above 30 in time slot 3 = {high_ES[0] + 1}")
print("--------------")

# Calculate the total value for each subscriber.
subscribers = np.sum(ES, axis=1)
print(subscribers)

# Calculate the average subscriber total.
mean_subscribers = np.mean(subscribers)

# Identify subscribers above the overall average.
above_ES_mean = subscribers > mean_subscribers
print(above_ES_mean)

# Count subscribers above the average.
count_above_ES_mean = np.sum(above_ES_mean)
print("--------------")

# Get the IDs of subscribers above the average.
subscribers_ids = np.where(above_ES_mean)[0] + 1

# Display the average, count, and subscriber IDs.
print(f"The Average is = {mean_subscribers:.2f} data units")
print(f"The Number of subscribers above average = {count_above_ES_mean}")
print(f"Subscriber IDs above average = {subscribers_ids}")
print("--------------")

# Define the lower and upper limits.
lower = 120
higher = 150

# Find subscribers whose totals fall within the range.
mask = (subscribers >= lower) & (subscribers <= higher)

# Extract the matching subscriber totals.
The_range = subscribers[mask]
print(f"The subscribers (true/false) = {mask}")
print(f"Subscribers between {lower} and {higher} = {The_range}")
print("--------------")

# Calculate the average value for each time slot.
hours_means = np.mean(ES, axis=0)

# Define labels for the five time slots.
Hours = ["Hour 1", "Hour 2", "Hour 3", "Hour 4", "Hour 5"]

# Get the number of subscribers and time slots.
num_subscribers, num_hours = ES.shape

# Generate distinct colors for each subscriber.
cmap = plt.colormaps["tab20"].resampled(num_subscribers)
colors = [cmap(i) for i in range(num_subscribers)]

# Create a dark-themed figure.
plt.figure(figsize=(10, 6), facecolor="#10131A")
ax = plt.gca()
ax.set_facecolor("#181B24")

# Initialize the stacked bar positions.
bottom = np.zeros(num_hours)

# Add each subscriber's values to the chart.
for i in range(num_subscribers):
    bars = plt.bar(
        Hours,
        ES[i],
        bottom=bottom,
        color=colors[i],
        label=f"Subscriber {i+1}"
    )

    # Display each value inside its bar segment.
    for j in range(len(bars)):
        bar = bars[j]
        height = ES[i][j]
        y_pos = bottom[j] + height / 2

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            y_pos,
            f"{height:.0f}",
            ha="center",
            va="center",
            fontsize=7,
            color="white"
        )

    # Update the stacked totals.
    bottom = bottom + ES[i]

# Display the total above each time slot.
for j in range(num_hours):
    plt.text(
        j,
        bottom[j] + 5,
        f"Total: {bottom[j]:.0f}",
        ha="center",
        va="bottom",
        fontsize=9,
        color="white",
        fontweight="bold"
    )

# Find the time slots with the highest and lowest totals.
max_id = np.argmax(bottom)
min_id = np.argmin(bottom)

# Highlight the maximum and minimum totals.
plt.text(
    max_id, bottom[max_id] + 22, "MAX",
    ha="center", va="bottom", fontsize=10,
    color="#A23B5D", fontweight="bold"
)
plt.text(
    min_id, bottom[min_id] + 22, "MIN",
    ha="center", va="bottom", fontsize=10,
    color="#243B6B", fontweight="bold"
)

# Set the chart's vertical range.
plt.ylim(0, bottom.max() * 1.07)

# Add the chart title and axis labels.
plt.title("Time Slots Highlighted (Max/Min)", fontsize=14, color="white")
plt.ylabel("Consumption (data units)", fontsize=10, color="white")
plt.xlabel("Time Slots", fontsize=10, color="white")

# Set tick label colors.
plt.xticks(color="white")
plt.yticks(color="white")

# Place the legend outside the chart.
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=8)

# Adjust spacing and display the chart.
plt.tight_layout()
plt.show()

# Identify all data values below 25.
ES_less_than_25_mask = ES < 25
print(ES_less_than_25_mask)

# Count values below 25 across the entire dataset.
total_less_than_25 = np.sum(ES_less_than_25_mask)

# Count values below 25 for each subscriber.
total_lass_than_25_s = np.sum(ES_less_than_25_mask, axis=1)

# Count values below 25 in each time slot.
total_less_than_25_h = np.sum(ES_less_than_25_mask, axis=0)

# Display all three counts.
print(f"Total values below 25 = {total_less_than_25}")
print(f"Values below 25 per subscriber = {total_lass_than_25_s}")
print(f"Values below 25 per time slot = {total_less_than_25_h}")
