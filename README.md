# Health Prediction Application

## Overview

The Health Prediction Application is a Python-based web application developed using Streamlit. It allows users to manage patient health records and predict potential health risks based on blood test parameters.

The application supports complete CRUD (Create, Read, Update, Delete) operations, input validation, machine learning-based prediction, and persistent data storage using SQLite.

---

## Features

### Patient Information Management

The application stores the following patient details:

* Full Name
* Date of Birth
* Email Address
* Glucose
* Haemoglobin
* Cholesterol
* Remarks (Generated using Machine Learning Prediction)

### CRUD Operations

* Create new patient records
* View existing patient records
* Update patient information
* Delete patient records

### Data Validation

* Valid email format validation
* Date of birth validation
* Numeric validation for blood test values

### Machine Learning Prediction

The application uses a Decision Tree Classifier built with Scikit-Learn to predict possible health risks based on:

* Glucose level
* Haemoglobin level
* Cholesterol level

The prediction result is automatically stored in the Remarks field.

### Persistent Storage

All patient records are stored in a SQLite database for persistent data management.

---

## Technology Stack

### Frontend

* Streamlit

### Backend

* Python

### Database

* SQLite

### Machine Learning

* Scikit-Learn (Decision Tree Classifier)

### Data Processing

* Pandas

---

## Project Structure

```text
health_predictor/

├── app.py
├── database.py
├── predictor.py
├── health_data.csv
├── patients.db
├── requirements.txt
└── README.md
```

### File Descriptions

#### app.py

Main Streamlit application responsible for:

* User interface
* Form handling
* CRUD operations
* Input validation
* Integration with database and prediction module

#### database.py

Handles all database operations including:

* Database creation
* Insert records
* Retrieve records
* Update records
* Delete records

#### predictor.py

Contains the machine learning model used for health risk prediction.

#### health_data.csv

Training dataset used by the machine learning model.

---

## Installation

### Clone the Repository

```bash
git clone <repository_url>
cd health_predictor
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open automatically in your default web browser.

---

## Machine Learning Workflow

1. Training data is loaded from health_data.csv.
2. A Decision Tree Classifier is trained using:

   * Glucose
   * Haemoglobin
   * Cholesterol
3. User inputs are passed to the trained model.
4. The model predicts a possible health risk category.
5. The prediction is stored in the Remarks field.

---

## Challenges Faced

One challenge encountered during development was implementing the health prediction functionality. Initially, an external AI service was considered, but API quota limitations led to the implementation of a custom machine learning model using Scikit-Learn.

Another challenge was implementing update functionality while maintaining a simple and user-friendly interface. This was addressed by creating a dedicated patient edit section within the application.

---

## Future Improvements

* Integration with external healthcare APIs
* Enhanced machine learning models using larger datasets
* Search and filter functionality
* User authentication and role management
* Dashboard analytics and reporting

---
