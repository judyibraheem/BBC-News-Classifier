# BBC News Classification
## Application Preview

![Application Interface](assets/app_screenshot.png)

![Classification Example](assets/prediction_example.png)
## Overview

This project focuses on building a machine learning model that automatically classifies news articles into one of five categories: Business, Entertainment, Politics, Sport, and Tech.

The project uses Natural Language Processing (NLP) techniques to process news articles and extract useful textual features. Two machine learning algorithms, Multinomial Naive Bayes and Linear Support Vector Machine (SVM), were trained and compared to determine which performs better for this classification task.

The final model is integrated into a Streamlit web application, allowing users to enter a news article and receive its predicted category.

## Live Demo

The application is deployed and publicly accessible through Streamlit Community Cloud.

`Try the BBC News Classifier: https://bbc-news-category.streamlit.app/`

## Dataset

The project uses the BBC News dataset (`BBC News Train.csv`), containing 1,490 news articles distributed across five categories.

The dataset contains three columns:

- `ArticleId`: Unique identifier for each article.
- `Text`: The actual news article.
- `Category`: The article's category (target variable).

The five categories are:

- Business
- Entertainment
- Politics
- Sport
- Tech

## Methodology

### 1. Exploratory Data Analysis (EDA)

The dataset was explored to understand its structure and identify potential data quality issues.

The analysis included:

- Checking dataset dimensions and column information.
- Identifying missing values.
- Checking for duplicate articles.
- Examining the distribution of news categories.
- Visualizing category distribution.
- Inspecting sample articles from each category.

### 2. Data Preprocessing

The dataset was cleaned before training.

The preprocessing steps included:

- Removing rows with missing text or category values.
- Removing duplicate articles based on their `Text` content.

The `ArticleId` column was not used as a model feature.

No manual text cleaning was performed. Instead, text processing was handled through the TF-IDF vectorizer.

### 3. Train-Test Split

The cleaned dataset was divided into:

- 80% training data.
- 20% testing data.

Stratified splitting was used to maintain the original category proportions in both sets. A random state of 42 was used for reproducibility.

### 4. Feature Extraction

TF-IDF (Term Frequency-Inverse Document Frequency) was used to convert news articles into numerical features that could be processed by machine learning algorithms.

Common English stopwords were removed during feature extraction.

Different TF-IDF configurations were used for the two models:

**Multinomial Naive Bayes:**

- Maximum features: 10,000.
- English stopword removal.

**Linear SVM:**

- Maximum features: 10,000.
- English stopword removal.
- Unigrams and bigrams (`ngram_range=(1, 2)`).
- Minimum document frequency of 2 (`min_df=2`).

### 5. Model Training

Two classification algorithms were implemented:

**Multinomial Naive Bayes**

Used as a baseline model. It is a probabilistic algorithm commonly applied to text classification tasks.

**Linear Support Vector Machine (SVM)**

Used as the main model. It is suitable for high-dimensional text data and works effectively with TF-IDF features.

Both models were implemented using Scikit-learn Pipelines, combining feature extraction and classification into a single workflow.

### 6. Model Evaluation

The models were evaluated using accuracy, precision, recall, and F1-score.

Three-fold cross-validation was also performed on the training data to examine the consistency of the Linear SVM model.

## Results

### Model Comparison

| Model                   | Test Accuracy |
| ----------------------- | ------------: |
| Multinomial Naive Bayes |        95.14% |
| Linear SVM              |        96.53% |

Both models achieved the same test accuracy on the held-out test set.

### Linear SVM Classification Report

### Linear SVM Classification Report

| Category             | Precision | Recall | F1-score | Support |
| -------------------- | --------: | -----: | -------: | ------: |
| Business             |      0.94 |   0.97 |     0.96 |      67 |
| Entertainment        |      1.00 |   0.98 |     0.99 |      53 |
| Politics             |      0.98 |   0.96 |     0.97 |      53 |
| Sport                |      0.94 |   1.00 |     0.97 |      68 |
| Tech                 |      0.98 |   0.89 |     0.93 |      47 |
| **Macro Average**    |  **0.97** | **0.96** | **0.96** | **288** |
| **Weighted Average** |  **0.97** | **0.97** | **0.97** | **288** |

**Overall Accuracy: 97% (288 test articles)**

### Cross-Validation

Three-fold cross-validation was performed on the training data.

- Fold 1: 95.83%
- Fold 2: 97.92%
- Fold 3: 92.71%
- Mean accuracy: 95.49%

The results indicate good overall performance, with some variation between folds.

### Final Model Selection

Linear SVM was selected as the final model for deployment.

Although both algorithms achieved the same test accuracy, Linear SVM demonstrated strong performance across all five categories.

After completing evaluation, the Linear SVM pipeline was retrained using the entire cleaned dataset and exported using Joblib.

## Streamlit Application

A web application was developed using Streamlit to make the trained model accessible through a simple interface.

Users can:

1. Enter or paste a news article.
2. Click the classification button.
3. View the predicted news category.

The application uses the exported TF-IDF and Linear SVM pipeline to classify new articles without requiring the model to be retrained.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Linear Support Vector Machine
- Joblib
- Streamlit

## Project Structure

```text
BBC-News-Classifier/
│
├── model/
│   └── news_classifier.pkl
│
├── notebook/
│   └── News_Classifier_notebook.ipynb
│
├── assets/
│   └── hero.png
│   └── business.png
│   └── entertainment.png
│   └── politics.png
│   └── sport.png
│   └── tech.png
│
├── app.py
├── app_prototype.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/judyibraheem/BBC-News-Classifier.git
cd BBC-News-Classifier
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Limitations

- The dataset contains a relatively limited number of articles compared to larger real-world news datasets.
- The model is trained on five predefined categories and cannot classify articles outside these categories.
- Performance may vary when classifying articles from different sources or writing styles.
- The model relies on textual patterns learned from the training dataset and may struggle with ambiguous or mixed-topic articles.

## Conclusion

This project demonstrates the use of Natural Language Processing and supervised machine learning for automatic news categorization.

By comparing Multinomial Naive Bayes and Linear SVM, the project explored two different approaches to text classification. Both achieved 97.32% test accuracy, while Linear SVM was selected for the final application.

The trained model was successfully integrated into a Streamlit application, providing a simple way to classify news articles using the completed machine learning pipeline.
