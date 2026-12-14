\# Student Performance Prediction



A Machine Learning-based web application that predicts a student's final grade using study time and previous exam grades.


## 📸 Project Screenshots

### Prediction Result
![Prediction Result](prediction.png)

### Prediction History
![Prediction History](history.png)




\## Features

\- Predicts final student grades using Machine Learning.

\- Interactive web interface built with Flask.

\- Stores prediction history using SQLite.

\- Displays total predictions and average predicted grade.

\- Shows model performance visualization.

\- Validates user inputs.



\## Technologies Used

\- Python

\- Pandas

\- Scikit-learn

\- Flask

\- SQLite

\- HTML

\- CSS

\- Matplotlib



\## Dataset

This project uses the Student Performance dataset from the UCI Machine Learning Repository.



\- 395 student records

\- 33 original columns

\- Selected features: Study Time, G1, G2

\- Target variable: G3 (Final Grade)



Grades are measured on a scale of 0–20.



\## Machine Learning Model

\- Algorithm: Linear Regression

\- Train-test split: 80:20

\- R² Score: 79.6%

\- Mean Absolute Error (MAE): Approximately 1.26 marks



These results are based on the project's test split and do not guarantee predictions for individual students.



\## Project Structure

```text

Student-Performance-Prediction/

├── app.py

├── main.py

├── dataset.py

├── var.py

├── student-mat.csv

├── student\_model.pkl

├── static/

│   ├── style.css

│   └── actual\_vs\_predicted.png

├── templates/

│   └── index.html

└── .gitignore

```



\## How to Run



1\. Clone the repository:

&#x20;  `git clone https://github.com/Sumayya24git/Student-Performance-Prediction.git`



2\. Open the project folder:

&#x20;  `cd Student-Performance-Prediction`



3\. Install dependencies:

&#x20;  `pip install flask pandas scikit-learn joblib matplotlib`



4\. Run the application:

&#x20;  `python app.py`



5\. Open your browser:

&#x20;  `http://127.0.0.1:5000`



\## Disclaimer

This application provides estimated academic grade predictions for educational purposes only. Predictions are not guaranteed results.



\## Author

Sumayya

