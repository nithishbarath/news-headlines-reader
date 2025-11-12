import requests
import webbrowser
from tkinter import *
from tkinter import ttk

# ---------- CONFIGURATION ----------
API_KEY = "af61e2876e54440ba911f2a434aac593"  # Your NewsAPI key
country = "us"        # 'in' for India, 'us' for USA, etc.
category = "general"  # general, business, entertainment, health, science, sports, technology
# ----------------------------------

# 🔗 API URL
url = f"https://newsapi.org/v2/top-headlines?country={country}&category={category}&apiKey={API_KEY}"

# 🌐 Fetch data from the API
response = requests.get(url)
data = response.json()

# 🧠 Tkinter window setup
root = Tk()
root.title("📰 News Headlines Reader")
root.geometry("750x550")
root.config(bg="white")

Label(root, text="📰 TOP NEWS HEADLINES 📰", font=("Arial", 18, "bold"), bg="white", fg="black").pack(pady=10)

# 🧾 Create a main frame with scrollbar
main_frame = Frame(root, bg="white")
main_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

# Canvas + Scrollbar setup
canvas = Canvas(main_frame, bg="white", highlightthickness=0)
scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=canvas.yview)
scrollable_frame = Frame(canvas, bg="white")

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar.pack(side=RIGHT, fill=Y)

# ✅ If data fetched successfully
if data["status"] == "ok" and data.get("totalResults", 0) > 0:
    articles = data["articles"]

    def open_link(url):
        webbrowser.open(url)

    for i, article in enumerate(articles, start=1):
        title = article['title']
        source = article['source']['name']
        link = article['url']

        # 📰 Headline
        headline = Label(scrollable_frame, text=f"{i}. {title}", font=("Arial", 12, "bold"),
                         bg="white", fg="blue", wraplength=700, justify=LEFT)
        headline.pack(anchor="w", pady=5)

        # 📡 Source
        src_label = Label(scrollable_frame, text=f"Source: {source}", font=("Arial", 10),
                          bg="white", fg="gray")
        src_label.pack(anchor="w")

        # 🔗 Clickable link
        link_label = Label(scrollable_frame, text="Read full article", font=("Arial", 10, "italic"),
                           bg="white", fg="green", cursor="hand2")
        link_label.pack(anchor="w", pady=(0, 10))
        link_label.bind("<Button-1>", lambda e, url=link: open_link(url))

else:
    Label(scrollable_frame, text="⚠️ No news found. Please check your API key, internet connection, or try another category.",
          font=("Arial", 12), bg="white", fg="red", wraplength=700, justify=LEFT).pack(pady=20)

# 🪟 Run the app
root.mainloop()
