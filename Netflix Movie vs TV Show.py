#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("netflix_titles.csv")

# Drop rows where release_year or type is missing
data = data.dropna(subset=['release_year', 'type'])

trend = data.groupby(['release_year', 'type']).size().unstack().fillna(0)

# Years Sort
trend = trend.sort_index()

# Show recent years data
print(trend.tail())

# Plot graph
plt.figure(figsize=(10,5))

plt.plot(trend.index, trend['Movie'], label='Movies')
plt.plot(trend.index, trend['TV Show'], label='TV Shows')

plt.title("Movies vs TV Shows Trend by Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.legend()
plt.grid(True)

plt.show()


# In[ ]:




