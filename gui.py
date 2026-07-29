import customtkinter as ctk
from news_fetcher import fetch_news
from gemini_analyzer import analyze_news

# ----------------------------
# App Settings
# ----------------------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("TrendSpark AI")
app.geometry("1000x800")

# ----------------------------
# Title
# ----------------------------

title = ctk.CTkLabel(
    app,
    text="🚀 TrendSpark AI",
    font=("Arial", 30, "bold")
)
title.pack(pady=15)

subtitle = ctk.CTkLabel(
    app,
    text="AI Powered Content Generator",
    font=("Arial", 16)
)
subtitle.pack()

# ----------------------------
# Main Frame
# ----------------------------

main_frame = ctk.CTkFrame(app)
main_frame.pack(fill="both", expand=True, padx=20, pady=20)

# ----------------------------
# Left Frame
# ----------------------------

left_frame = ctk.CTkFrame(main_frame)
left_frame.pack(side="left", fill="y", padx=10, pady=10)

# ----------------------------
# Right Frame
# ----------------------------

right_frame = ctk.CTkFrame(main_frame)
right_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

# ----------------------------
# Left Title
# ----------------------------

left_title = ctk.CTkLabel(
    left_frame,
    text="👤 User Details",
    font=("Arial", 20, "bold")
)
left_title.pack(pady=20)

# ----------------------------
# Name
# ----------------------------

name_label = ctk.CTkLabel(left_frame, text="Name")
name_label.pack(anchor="w", padx=20)

name_entry = ctk.CTkEntry(
    left_frame,
    width=250,
    placeholder_text="Enter your name"
)
name_entry.pack(pady=(5, 15))

# ----------------------------
# Platform
# ----------------------------

platform_label = ctk.CTkLabel(left_frame, text="Platform")
platform_label.pack(anchor="w", padx=20)

platform_menu = ctk.CTkOptionMenu(
    left_frame,
    values=[
        "Instagram",
        "YouTube",
        "LinkedIn",
        "X"
    ]
)
platform_menu.pack(pady=(5, 15))

# ----------------------------
# Category
# ----------------------------

category_label = ctk.CTkLabel(left_frame, text="Category")
category_label.pack(anchor="w", padx=20)

category_menu = ctk.CTkOptionMenu(
    left_frame,
    values=[
        "AI Tools",
        "Food",
        "Travel",
        "Fitness",
        "Fashion",
        "Gaming",
        "Education",
        "Health",
        "Finance"
    ]
)
category_menu.pack(pady=(5, 15))

# ----------------------------
# Audience
# ----------------------------

audience_label = ctk.CTkLabel(left_frame, text="Audience")
audience_label.pack(anchor="w", padx=20)

audience_menu = ctk.CTkOptionMenu(
    left_frame,
    values=[
        "Students",
        "Professionals",
        "Entrepreneurs",
        "Content Creators",
        "Working Professionals"
    ]
)
audience_menu.pack(pady=(5, 15))

# ----------------------------
# Content Style
# ----------------------------

style_label = ctk.CTkLabel(left_frame, text="Content Style")
style_label.pack(anchor="w", padx=20)

style_menu = ctk.CTkOptionMenu(
    left_frame,
    values=[
        "Educational",
        "Funny",
        "Storytelling",
        "Motivational",
        "News",
        "Informative"
    ]
)
style_menu.pack(pady=(5, 20))

# ----------------------------
# Right Title
# ----------------------------

right_title = ctk.CTkLabel(
    right_frame,
    text="🤖 AI Suggestions",
    font=("Arial", 20, "bold")
)
right_title.pack(pady=20)

# ----------------------------
# Output Box
# ----------------------------

output_box = ctk.CTkTextbox(
    right_frame,
    width=600,
    height=500,
    font=("Arial", 14)
)
output_box.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True
)

# Default Message

output_box.insert(
    "end",
    "👋 Welcome to TrendSpark AI\n\n"
    "Select your preferences on the left and click 'Generate Ideas'."
)

# ----------------------------
# Generate Function
# ----------------------------

def generate_ideas():

    generate_button.configure(
        text="Generating...",
        state="disabled"
    )

    # Get user selections
    name = name_entry.get()
    platform = platform_menu.get()
    category = category_menu.get()
    audience = audience_menu.get()
    style = style_menu.get()

    output_box.delete("1.0", "end")
    output_box.insert("end", "⏳ Fetching latest news...\n\n")
    app.update()

    try:
        # Fetch news
        news = fetch_news(category)

        output_box.insert("end", "🤖 Gemini is analyzing...\n\n")
        app.update()

        # Analyze
        result = analyze_news(
            news,
            platform,
            audience,
            style
        )

        output_box.delete("1.0", "end")

        output_box.insert(
            "end",
            f"👋 Hello {name}\n\n"
            f"Platform : {platform}\n"
            f"Category : {category}\n"
            f"Audience : {audience}\n"
            f"Style    : {style}\n\n"
        )

        output_box.insert("end", result)

    except Exception as e:

        output_box.delete("1.0", "end")

        output_box.insert(
            "end",
            "❌ Something went wrong!\n\n"
            "Please check your internet connection or API keys.\n\n"
        )

        output_box.insert("end", str(e))

    finally:

        generate_button.configure(
            text="🚀 Generate Ideas",
            state="normal"
        )

# ----------------------------
# Generate Button
# ----------------------------

generate_button = ctk.CTkButton(
    left_frame,
    text="🚀 Generate Ideas",
    width=250,
    command=generate_ideas
)
generate_button.pack(pady=30)

# ----------------------------
# Run App
# ----------------------------

app.mainloop()