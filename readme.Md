# 📚 Manga & Manwha Analytics CLI

A powerful and optimized **Command Line Interface (CLI)** based Python application designed to quickly search, filter, and analyze a massive manga dataset containing approximately **82,889 rows and 24 columns**.

This project is built using **Object-Oriented Programming (OOP)** principles and follows **Pandas** best practices, ensuring memory-efficient data handling without using unnecessary loops.

---

## ✨ Features

1. **Manga Search:** Case-insensitive search logic that accurately matches any user input (regardless of uppercase or lowercase letters) and displays the top 20 results sorted by score and rank.
2. **Top 10 Highest Rating:** Displays the top 10 highest-rated and most popular manga in the dataset.
3. **Top 10 Lowest Rating:** Displays the 10 lowest-rated manga in the dataset (filtering out 0 scores to ensure valid data).
4. **Search by Genres:** Filter manga by specific genres or categories (e.g., Action, Romance, Sci-Fi).
5. **Filter by Score:** Displays a list of manga with a score greater than or equal to the score provided by the user.
6. **Filter by Genres & Score:** An advanced filter to find manga that simultaneously satisfy both a specific genre and a minimum score requirement.
7. **Memory-Efficient Data Processing:** The entire project utilizes Pandas' vectorized operations, allowing it to process 82,000+ rows of data in the blink of an eye without using `for` or `while` loops.

---

## 📂 Project Structure

```text
Manga-Analytics-Project/
│
├── main.py              # User Interface (CLI Menu, Input/Output)
├── manwha.py            # Core Logic & Data Processing (Manga Class)
└── Dataset/
    └── manga_dataset.csv # Main dataset with 82,889 rows (to be added manually)


🛠️ Requirements
To run this project, you must have Python 3.x and the Pandas library installed on your computer.

Bash
pip install pandas
🚀 How to Run
Navigate to the project directory:

Bash
cd Manga-Analytics-Project
Place your manga_dataset.csv file inside the Dataset folder.

Run the main.py file:

Bash
python main.py
💻 Code Overview
manwha.py (Backend Logic)
It defines a Manga class to load the Pandas DataFrame and perform object-oriented data filtering. It features a centralized iterator(var) function to display the output cleanly.

main.py (Frontend Interface)
It handles user interaction using an infinite loop and an if-else structural menu, allowing the user to select options and query data continuously until they choose to exit.

🎯 Project Highlights (Why this is unique?)
Age & Experience: This project was developed by a 17-year-old 11th-grade student, showcasing a strong grasp of Python backend development and data analysis.

Optimized Performance: To handle a large dataset smoothly, the code uses dropna(subset=[...]) and case-insensitive indexing to avoid memory leaks or slowdowns.

Developed with 💖 using Python and Pandas.