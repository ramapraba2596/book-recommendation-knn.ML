📚 Book Recommendation Engine using KNN

This project is part of the FreeCodeCamp Machine Learning Certification.

---

🚀 Project Overview

This project builds a Book Recommendation System using the K-Nearest Neighbors (KNN) algorithm.

It recommends similar books based on user rating patterns.

---

🧠 How It Works

- Users rate books (1–10 scale)
- Books with similar rating patterns are considered similar
- KNN finds the "nearest" books using cosine similarity

---

📊 Dataset

- Book-Crossing Dataset
- 1.1 Million Ratings
- 270,000 Books
- 90,000 Users

---

⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn

---

🔧 Data Preprocessing

To improve accuracy:

- Removed users with less than 200 ratings
- Removed books with less than 100 ratings
- Created a pivot table (Books × Users)

---

🧪 Model Used

- K-Nearest Neighbors (KNN)
- Metric: Cosine Similarity
- Algorithm: Brute Force

---

📌 Function

def get_recommends(book_name):

✔ Input:

- Book title (string)

✔ Output:

- List containing:
  - Input book
  - 5 recommended books with similarity distance

---

▶️ Example

get_recommends("The Queen of the Damned (Vampire Chronicles (Paperback))")

✅ Output

[
  'The Queen of the Damned (Vampire Chronicles (Paperback))',
  [
    ['Catch 22', 0.79],
    ['The Witching Hour (Lives of the Mayfair Witches)', 0.74],
    ['Interview with the Vampire', 0.73],
    ['The Tale of the Body Thief (Vampire Chronicles (Paperback))', 0.53],
    ['The Vampire Lestat (Vampire Chronicles, Book II)', 0.51]
  ]
]

---

📁 Project Structure

📦 book-recommendation-knn
 ┣ 📜 book_recommendation_knn.ipynb
 ┣ 📜 README.md

---

🔗 Colab Notebook

👉 Paste your Google Colab link here
(Make sure sharing is set to "Anyone with the link")

---

💡 Key Concepts

- Recommendation Systems
- Collaborative Filtering
- Cosine Similarity
- KNN Algorithm

---

🙌 Author

Ramapraba kumaran

---

⭐ Acknowledgement

- FreeCodeCamp
- Book-Crossing Dataset
