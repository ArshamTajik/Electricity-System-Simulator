import numpy as np
import matplotlib.pyplot as plt
ES = np.array([[34, 45, 25, 56, 59],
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
[45, 53, 43, 46, 20]])
print(ES)
print("--------------")
first = ES[0 : 11]
Mean_ES = np.mean(first, axis = 0)
print("mean hours =", Mean_ES)
print("--------------")
sum_ES = np.sum(ES, axis = 0)
print("total hours =", sum_ES)
print("--------------")
sum_twotofive = ES[1 : 6]
print(sum_twotofive)
print("--------------")
sum_EStwotofive = np.sum(sum_twotofive)
print("total 2 to 5 =", sum_EStwotofive)
print("--------------")
sum_ES = np.sum(ES, axis = 0)
print("total hours =", sum_ES)
ES_index = np.argmax(sum_ES)
print(f"The Highest hour is {ES_index + 1}")
print("--------------")
hour_three = ES[:, 2]
high_ES = np.where(hour_three > 30)
print(f"The highest usage of ES in hour 6 greater > 30 = {high_ES[0] + 1} ")
print("--------------")
subscribers = np.sum(ES, axis = 1)
print(subscribers)
mean_subscribers = np.mean(subscribers)
above_ES_mean = subscribers > mean_subscribers
print(above_ES_mean)
count_above_ES_mean = np.sum(above_ES_mean)
print("--------------")
subscribers_ids = np.where(above_ES_mean)[0] + 1
print(f"The Average is = {mean_subscribers:.2f} Kwh")
print(f"The Number of subscribers Average is = {count_above_ES_mean}")
print(f"subscribers IDs Average is = {subscribers_ids}")
print("--------------")
subscribers = np.sum(ES, axis = 1)
lower = 120
higher = 150
mask = (subscribers >= lower) & (subscribers <= higher)
The_range = subscribers[mask]
print(f"The subscribers (true/false) = {mask} ")
print(f"subscribers between {lower} and {higher} = {The_range}")
print("--------------")
hours_means = np.mean(ES, axis = 0)
Hours = ["Hour 10", "Hour 2", "Hour 6", "Hour 8", "Hour 10n"]
num_subscribers, num_hours = ES.shape

cmap = plt.colormaps["tab20"].resampled(num_subscribers)
colors = [cmap(i) for i in range(num_subscribers)]

plt.figure(figsize=(10, 6), facecolor="#10131A")
ax = plt.gca()
ax.set_facecolor("#181B24")

bottom = np.zeros(num_hours)

for i in range(num_subscribers):
    bars = plt.bar(Hours, ES[i], bottom=bottom, color=colors[i], label=f"Subscriber {i+1}")
    for j in range(len(bars)):
        bar = bars[j]
        height = ES[i][j]
        y_pos = bottom[j] + height / 2
        plt.text(bar.get_x() + bar.get_width()/2, y_pos, f"{height:.0f}", ha='center', va='center', fontsize=7, color="white")
    bottom = bottom + ES[i]

for j in range(num_hours):
    plt.text(j, bottom[j] + 5, f"Total: {bottom[j]:.0f}", ha='center', va='bottom', fontsize=9, color="white", fontweight='bold')

max_id = np.argmax(bottom)
min_id = np.argmin(bottom)

plt.text(max_id, bottom[max_id] + 22, "MAX", ha='center', va='bottom', fontsize=10, color="#A23B5D", fontweight='bold')
plt.text(min_id, bottom[min_id] + 22, "MIN", ha='center', va='bottom', fontsize=10, color="#243B6B", fontweight='bold')

plt.ylim(0, bottom.max() * 1.07)

plt.title("Hours Highlightes (max/min)", fontsize=14, color = "white")
plt.ylabel("Average (kW)" ,fontsize = 10, color = "white")
plt.xlabel("The hours", fontsize = 10, color = "white")
plt.xticks(color = "white")
plt.yticks(color = "white")
plt.legend(bbox_to_anchor=(1.05, 1), loc="upper left", fontsize=8)
plt.tight_layout()
plt.show()

ES_less_than_25_mask = ES < 25
print(ES_less_than_25_mask)
total_less_than_25 = np.sum(ES_less_than_25_mask)
total_lass_than_25_s = np.sum(ES_less_than_25_mask, axis = 1)
total_less_than_25_h = np.sum(ES_less_than_25_mask, axis = 0)

print(f"total less than 25 in all = {total_less_than_25}")
print(f"total less than 25 in each subscribers = {total_lass_than_25_s}")
print(f"total less than 25 in each hours = {total_less_than_25_h}")

