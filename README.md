
# Student Marks Prediction using Machine Learning

A beginner-friendly Machine Learning project that predicts student marks based on daily study hours using Linear Regression.

## Project Information

- **Author:** Adarsh Choudhary
- **Course:** B.Tech Computer Science and Engineering
- **Domain:** Artificial Intelligence and Machine Learning
- **Project Type:** Machine Learning

## Project Overview

This project uses Linear Regression to predict the estimated marks of a student based on the number of hours they study per day.

The model is trained using a sample dataset containing study hours and marks. It also evaluates model performance and generates an Actual vs Predicted graph.

## Objectives

- To understand the basic concepts of Machine Learning.
- To implement Linear Regression.
- To study the relationship between study hours and marks.
- To predict estimated marks for new input data.
- To evaluate model performance using MAE and R2 Score.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

## Features

- Reads student data from a CSV file.
- Trains a Linear Regression model.
- Calculates MAE and R2 Score.
- Generates an Actual vs Predicted graph.
- Accepts study hours as user input.
- Displays estimated marks.

## Methodology

1. Load the student dataset using Pandas.
2. Separate study hours and marks.
3. Train the Linear Regression model.
4. Evaluate the model using performance metrics.
5. Generate a graph to compare actual and predicted marks.
6. Take new study hours as input and predict estimated marks.

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/arshch2920-lab/Student-Marks-Prediction-ML.git
```

### Step 2: Open Project Folder

```bash
cd Student-Marks-Prediction-ML
```

### Step 3: Create Virtual Environment

```bash
python3 -m venv venv
```

### Step 4: Activate Virtual Environment

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Project

```bash
python3 main.py
```

## Sample Output

Example input:

- Study Hours: 5

Example predicted output:

- Estimated Demonstration Marks: 51.85 / 100

Model evaluation from the sample run:

- MAE: 0.24
- R2 Score: 1.000

## Project Structure

```text
Student-Marks-Prediction-ML/
│
├── data/
├── outputs/
│   ├── actual_vs_predicted.png
│   └── student_marks_model.pkl
│
├── main.py
├── student_data.csv
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: The exact folder structure may differ slightly depending on the files included in the repository.*

## Future Scope

- Use a larger real-world student dataset.
- Include attendance and assignment scores.
- Try additional Machine Learning algorithms.
- Develop a simple web interface for predictions.

## Limitations

The project uses a small dataset of 30 illustrative/synthetic records for educational purposes. The predictions are demonstrations only and are not guaranteed real exam results. The model should not be used to judge a student's actual ability.

## GitHub Repository

https://github.com/arshch2920-lab/Student-Marks-Prediction-ML

## Author

**Adarsh Choudhary**  
B.Tech Computer Science and Engineering
