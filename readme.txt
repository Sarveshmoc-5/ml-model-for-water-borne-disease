Water-Borne Disease Prediction Dashboard
About this project

This project is a small and beginner-friendly Machine Learning web application that helps understand how harmful water can be and what kind of water-borne diseases may occur.

The main idea behind this project is simple. In many real situations, we may want to analyze water quality, but we may not have real sensors. So instead of using sensors, this project uses historic data and user-entered values.

The user-entered values act like virtual real-time sensor data. The system then compares this data with historic patterns and predicts the risk level of water.

This project is mainly created for learning and academic purposes.

What this application does

Takes water quality values from the user

Uses a trained Machine Learning model to analyze the data

Predicts how harmful the water is

Displays possible water-borne diseases

Shows everything in a simple dashboard layout

This project does not give medical advice. It only shows possible risks based on data patterns.

Technologies used

Python for programming

Pandas and NumPy for data handling

Scikit-learn for Machine Learning

Random Forest algorithm for prediction

Flask for backend web development

HTML and CSS for frontend dashboard

Pickle for saving the trained ML model

How the project works (simple explanation)

A historic dataset is collected and used to train the Machine Learning model.

Disease case values in the dataset are converted into risk levels.

The trained model is saved for later use.

The user enters new water quality values in the web application.

These values act as virtual sensor data.

The model analyzes the data and predicts the water risk level.

The dashboard displays the harmfulness level and possible diseases.

Project structure

water_disease_webapp
│
├── app.py
├── train_model.py
├── model.pkl
├── dataset.csv
│
├── templates
│ └── dashboard.html
│
└── static
└── dashboard.css

Input values

The user enters the following values:

Water temperature

Rainfall

Turbidity

pH value

These values are used by the ML model to predict water quality risk.

Output shown on the dashboard

Water harmfulness level:

Low

Medium

High

Possible water-borne diseases shown:

Cholera

Typhoid

Diarrhea

Dysentery

Hepatitis A

The diseases displayed depend on the predicted risk level.

How to run the project

Step 1: Install required libraries

pip install flask pandas numpy scikit-learn

Step 2: Train the Machine Learning model

python train_model.py

This will create the model.pkl file.

Step 3: Run the web application

python app.py

Step 4: Open the browser and visit

http://127.0.0.1:5000

Why sensors are not used

This project is created for learning and academic purposes. Since real IoT sensors are not available, manual input is treated as virtual sensor data. This approach is commonly accepted for student projects.

Future improvements

Add graphs and charts

Store user data in a database

Connect real IoT sensors

Deploy the application online

Add login system and user history

Final note

This project is suitable for students and beginners who want to learn how Machine Learning can be combined with web applications. It is simple, practical, and easy to explain during viva or presentations.

Created as a student learning project
Water-Borne Disease Prediction using Machine Learning and Web Dashboard