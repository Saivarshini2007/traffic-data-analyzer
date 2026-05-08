import numpy as np
data=np.genfromtxt(
    "traffic.csv",
    dtype=str,
    delimiter=",",
    skip_header=1
)
print("Data Loaded!!")

traffic = data[:,2].astype(int)
timestamps= data[:,0]

#average traffic
avg_traffic=np.mean(traffic)
print("Average Traffic:",avg_traffic)

#highest traffic
max_traffic= np.max(traffic)
print("Highest Traffic:",max_traffic)

#lowest traffic
min_traffic = np.min(traffic)
print("Lowest Traffic:",min_traffic)

#peak hours 
hours = np.array([
    int(t.split(" ")[1].split(":")[0])
    for t in timestamps
])

peak_index = np.argmax(traffic)
peak_hour = hours[peak_index]

print("Peak Hour:", peak_hour)
print("Peak Traffic:", traffic[peak_index])

#congestion analysis
congestion = traffic > avg_traffic
congestion_count = np.sum(congestion)

print("Congested time points:", congestion_count)

print("Congested Hours:")
print(hours[congestion])