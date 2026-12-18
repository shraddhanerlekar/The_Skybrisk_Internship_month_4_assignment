# The_Skybrisk_Internship_month_4_assignment

# 🎬 Movie Recommendation System (Content-Based)

## 📌 Project Overview

This project is a **Content-Based Movie Recommendation System** built using the TMDB 5000 dataset.
It recommends movies similar to a given movie based on features like **genres, keywords, cast, crew, and overview**.

---

## 🎯 Objective

To build a system that suggests movies based on user preferences using **text similarity (NLP techniques)**.

---

## 📂 Dataset

* TMDB 5000 Movies Dataset
* TMDB 5000 Credits Dataset

---

## ⚙️ Technologies Used

* Python 🐍
* Pandas
* NumPy
* Scikit-learn
* NLP (CountVectorizer)

---

## 🛠️ Project Workflow

### 1️⃣ Data Cleaning

* Merged movies and credits datasets
* Removed unnecessary columns
* Handled missing values

### 2️⃣ Feature Engineering

* Extracted important features:

  * Genres
  * Keywords
  * Cast
  * Crew (Director)
  * Overview
* Combined all features into a single column called **"tags"**

### 3️⃣ Text Processing

* Converted text to lowercase
* Removed spaces between words

### 4️⃣ Vectorization

* Used **CountVectorizer** to convert text into numerical form

### 5️⃣ Similarity Calculation

* Used **Cosine Similarity** to find similarity between movies

### 6️⃣ Recommendation System

* Built a function that recommends **Top 5 similar movies**

---

## 💡 Example

```python
recommend('Avatar')
```

### Output:

* Aliens
* Moonraker
* Alien
* Alien³
* Silent Running

---

## 📊 Key Features

✔ Content-based filtering
✔ NLP-based text similarity
✔ Fast movie recommendations
✔ Clean and simple implementation

---

## 🚀 Future Improvements

* Add web app using Streamlit
* Include movie posters
* Improve recommendations using TF-IDF
* Deploy as a web application

---

## ⭐ Conclusion

This project demonstrates how **Natural Language Processing (NLP)** and **Machine Learning concepts** can be used to build a real-world recommendation system.
