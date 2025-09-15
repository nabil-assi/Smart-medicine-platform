import matplotlib.pyplot as plt
from collections import Counter

def plot_medicine_distribution(medicines):
    categories = [med.category for med in medicines]
    counts = Counter(categories)
    plt.bar(counts.keys(), counts.values())
    plt.title("Medicine Distribution by Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.show()
