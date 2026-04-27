# 📚 Book Recommendation Engine using KNN

import numpy as np
import pandas as pd
from sklearn.neighbors import NearestNeighbors

# -----------------------------
# 1. Load Dataset
# -----------------------------
books = pd.read_csv('BX-Books.csv', sep=';', encoding='latin-1', on_bad_lines='skip')
ratings = pd.read_csv('BX-Book-Ratings.csv', sep=';', encoding='latin-1', on_bad_lines='skip')
users = pd.read_csv('BX-Users.csv', sep=';', encoding='latin-1', on_bad_lines='skip')

# -----------------------------
# 2. Rename Columns
# -----------------------------
books.columns = ['ISBN', 'title', 'author', 'year', 'publisher', 'img_s', 'img_m', 'img_l']
ratings.columns = ['user_id', 'ISBN', 'rating']
users.columns = ['user_id', 'location', 'age']

# -----------------------------
# 3. Merge Data
# -----------------------------
df = pd.merge(ratings, books, on='ISBN')

# -----------------------------
# 4. Data Cleaning
# -----------------------------

# Remove users with less than 200 ratings
user_counts = df['user_id'].value_counts()
df = df[df['user_id'].isin(user_counts[user_counts >= 200].index)]

# Remove books with less than 100 ratings
book_counts = df['title'].value_counts()
df = df[df['title'].isin(book_counts[book_counts >= 100].index)]

# -----------------------------
# 5. Create Pivot Table
# -----------------------------
book_pivot = df.pivot_table(index='title', columns='user_id', values='rating').fillna(0)

# -----------------------------
# 6. Build KNN Model
# -----------------------------
model = NearestNeighbors(metric='cosine', algorithm='brute')
model.fit(book_pivot.values)

# -----------------------------
# 7. Recommendation Function
# -----------------------------
def get_recommends(book_name):
    
    # If book not found
    if book_name not in book_pivot.index:
        return [book_name, []]
    
    # Get index of the book
    idx = book_pivot.index.get_loc(book_name)
    
    # Find nearest neighbors
    distances, indices = model.kneighbors(
        book_pivot.iloc[idx, :].values.reshape(1, -1),
        n_neighbors=6
    )
    
    recommended_books = []
    
    # Skip first one (same book)
    for i in range(1, len(distances.flatten())):
        recommended_books.append([
            book_pivot.index[indices.flatten()[i]],
            float(distances.flatten()[i])
        ])
    
    return [book_name, recommended_books]


# -----------------------------
# 8. Test Example
# -----------------------------
print(get_recommends("The Queen of the Damned (Vampire Chronicles (Paperback))"))