# 🚗 AI Car Affordability Intelligence

### Machine Learning · Financial Analysis · Streamlit · Python

**Make smarter car-buying decisions with machine learning.**

AI Car Affordability Intelligence is a machine learning-powered web application that estimates a suitable car purchase budget based on a user's age, annual salary, and net worth. Built with Python, Scikit-learn-compatible preprocessing, and Streamlit, the application transforms personal financial inputs into a personalized car budget estimate and recommends vehicles within a similar price range.

Unlike traditional car search platforms that focus primarily on vehicle specifications and prices, this project takes a finance-first approach to car buying. It helps users explore vehicles that align with their estimated purchasing capacity before making a decision.

The application combines a trained prediction model, feature scaling, customizable financial weighting, and a curated collection of car models to create an interactive car affordability experience.

## ✨ Key Features

- **AI-Powered Budget Estimation:** Predicts an estimated car purchase budget using age, net worth, and a calculated affordability feature.
- **Personalized Financial Inputs:** Allows users to enter their age, salary, and net worth to generate an individualized estimate.
- **Customizable Budget Influence:** Lets users adjust the relative influence of salary and net worth through an interactive slider.
- **Machine Learning Integration:** Loads a trained model and preprocessing scaler to generate predictions from user inputs.
- **Smart Car Recommendations:** Identifies vehicles priced within ₹1,50,000 above or below the predicted budget.
- **Visual Car Gallery:** Displays recommended vehicles with images, model names, and prices.
- **Flexible Sorting:** Sorts recommended cars by price or model name in ascending or descending order.
- **Interactive Web Interface:** Provides a simple Streamlit interface for entering financial details and exploring recommendations.

## 🧠 How It Works

1. **Financial Data Input:** The user enters their age, salary, and net worth.
2. **Budget Influence Configuration:** The user chooses how much weight salary should have relative to net worth.
3. **Feature Calculation:** The application calculates a financial affordability feature using the selected weighting.
4. **Feature Scaling:** The input features are transformed using a saved scaler.
5. **Budget Prediction:** The trained machine learning model predicts an estimated car purchase budget.
6. **Vehicle Matching:** The application filters its available car catalogue to identify vehicles within ₹1,50,000 of the predicted budget.
7. **Recommendation Display:** Matching vehicles are displayed with images and prices, with options to sort the results.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| NumPy | Numerical operations and input preparation |
| Pandas | Data manipulation and vehicle data management |
| Joblib | Loading saved model and scaler artifacts |
| Machine Learning | Predicting estimated car affordability |
| CSV | Storing and managing car-related datasets |
| Jupyter Notebook | Model experimentation and analysis |

## 📂 Project Structure

```text
python_workspace/
│
├── app_car1.py                  # Main Streamlit application
├── Notebook_OK.ipynb            # Jupyter notebook for analysis/model work
├── car_data.csv                 # Car-related dataset
├── car_purchasing.csv            # Car purchasing dataset
├── Sport car price.csv           # Sports car price dataset
├── cleaned_supercar_data.csv     # Cleaned supercar dataset
├── indian_car_data_200.csv       # Indian car dataset
├── cars_image1/                  # Vehicle images
├── langchain_test.py             # Separate LangChain experiment
├── model.pkl                     # Trained model artifact (required)
├── scaler.pkl                    # Preprocessing scaler (required)
└── README.md                     # Project documentation
```

*Note: The model and scaler files are required by the application code. Ensure they are present locally or provide a reproducible way to generate them before running the application.*

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jannatgarg2005/python_workspace.git
cd python_workspace
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install streamlit pandas numpy scikit-learn joblib
```

Use compatible package versions for the versions with which the saved model and scaler were created.

### 4. Verify model files

Ensure the following files are available in the project root:

- `model.pkl`
- `scaler.pkl`

These files are loaded when the application starts.

### 5. Launch the application

```bash
streamlit run app_car1.py
```

Open the local URL displayed in the terminal to use the application.

## 💡 Use Cases

- Estimate a car purchase budget based on personal financial information.
- Explore vehicles that fall within a predicted budget range.
- Compare different vehicle options before researching financing.
- Understand how different salary and net-worth weightings affect the application's affordability estimate.
- Explore the application of machine learning to consumer financial decision support.

## ⚠️ Important Considerations

- The estimated budget is a model prediction, not a guarantee of financial affordability.
- Actual affordability depends on expenses, existing debt, savings, insurance, maintenance, taxes, interest rates, and other financial commitments.
- Vehicle prices in the catalogue may differ from current on-road prices and should be independently verified.
- The recommendation engine only considers vehicles included in its predefined catalogue.
- Model quality depends on the training data, preprocessing, and evaluation methodology.

The application should be treated as an exploratory decision-support tool rather than a substitute for a comprehensive financial assessment.

## 🔮 Future Improvements

- Add monthly EMI and loan affordability calculations.
- Incorporate expenses, liabilities, savings, and emergency-fund requirements.
- Expand the vehicle catalogue with verified and regularly updated prices.
- Add model evaluation metrics and explainability visualizations.
- Compare predicted budgets against alternative affordability rules.
- Improve the interface with interactive financial charts and a more detailed recommendation dashboard.
- Deploy the application publicly for easier access.

## 🎯 Learning Outcomes

This project demonstrates the application of machine learning to a practical financial decision-making problem. It combines user input handling, feature engineering, preprocessing, model inference, tabular data processing, recommendation filtering, and interactive application development.

It also highlights the importance of translating a trained model into a usable interface that helps users interpret predictions and explore relevant options.

## 👨‍💻 Author

**Jannat Garg**

Computer Science & Engineering | Machine Learning | Artificial Intelligence

---

⭐ If you find this project useful, consider giving the repository a star!
