import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("trending_products.csv")

def show_all():
    print("\nAll Trending Products:\n")
    print(df)

def find_by_category():
    cat = input("Enter category: ")
    results = df[df["Category"].str.lower() == cat.lower()]
    if results.empty:
        print("No products found.")
    else:
        print(results)

def top_trending():
    print("\nTop Trending Products:\n")
    top = df.sort_values(by="Popularity Score", ascending=False).head(5)
    print(top)

def show_graph():
    df.plot(kind="bar", x="Product Name", y="Popularity Score")
    plt.title("Trending Products")
    plt.show()

while True:
    print("\n--- Trending Product Finder ---")
    print("1. Show all products")
    print("2. Find by category")
    print("3. Show top trending products")
    print("4. Show trending graph")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_all()
    elif choice == "2":
        find_by_category()
    elif choice == "3":
        top_trending()
    elif choice == "4":
        show_graph()
    elif choice == "5":
        break
    else:
        print("Invalid choice")
