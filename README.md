✈️ Flight Price Prediction

This project predicts flight ticket prices based on multiple features such as airline, source city, destination city, number of stops, class, departure/arrival time, duration, and days left before departure.

The dataset used (sample_2000.csv) contains 2000 flight records, and machine learning models are applied to predict ticket prices with high accuracy.

📂 Project Structure
├── sample_2000.csv       # Dataset
├── model.pkl             # Trained machine learning model
├── app.py                # Streamlit frontend
├── flight_model.py       # Model training and saving script
├── visualize.py          # Data visualization script
└── README.md             # Project documentation

⚙️ Tech Stack

Python (pandas, numpy, scikit-learn, seaborn, matplotlib)

Machine Learning: Linear Regression, Random Forest, Gradient Boosting

Streamlit: Frontend interface

Pickle: Model saving/loading

📊 Features Used

airline – Name of the airline

source_city – Flight starting city

departure_time – Morning/Afternoon/Evening/Night

stops – Number of stops

arrival_time – Morning/Afternoon/Evening/Night

destination_city – Destination city

class – Economy/Business

duration – Total flight duration (hours)

days_left – Days left before departure

price – Target variable

📈 Model Performance

Best Model: Gradient Boosting Regressor

R² Score: ~0.946

MAE: ~0.19

RMSE: ~0.25

📸 Example Visualizations

Average price by airline

Average price by stops

Price trend vs days left

Heatmap of routes (Source → Destination)