APP LINK:https://flightprice-3jqhsq87quzqmqcyjeubes.streamlit.app/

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

<img width="871" height="599" alt="image" src="https://github.com/user-attachments/assets/b694744f-7e91-4509-bc4d-b545e2a43137" />

<img width="561" height="396" alt="image" src="https://github.com/user-attachments/assets/b99a6efd-7ac9-42a5-bb39-ff1b7f80c514" />

<img width="871" height="550" alt="image" src="https://github.com/user-attachments/assets/88920c2b-2afa-4b9c-b034-dd1708dec94a" />

<img width="561" height="396" alt="image" src="https://github.com/user-attachments/assets/c188f0fc-ef11-4242-ab74-54bc0a1261c5" />

<img width="716" height="539" alt="image" src="https://github.com/user-attachments/assets/76c71ba8-eb99-4a4c-8742-0a73989ea1e0" />

<img width="937" height="550" alt="image" src="https://github.com/user-attachments/assets/b87ab51d-c7f4-4462-857f-1bb9e5803e50" />

VISUAL REPRESENTATION:

<img width="1979" height="1180" alt="image" src="https://github.com/user-attachments/assets/94933a9a-fb06-4568-bb69-d4d22f13f322" />

<img width="1697" height="1301" alt="image" src="https://github.com/user-attachments/assets/0614a506-6132-4a4c-9873-fa6a3451310f" />


📝 Conclusion

This project demonstrates how machine learning can be applied to predict flight prices using historical data. After experimenting with multiple algorithms, Gradient Boosting provided the best results with an R² score of ~0.946, showing that the model can capture most of the variation in ticket prices.

The interactive Streamlit app allows users to input flight details (such as airline, stops, departure time, and days left) and instantly get a predicted price, making it practical and user-friendly.

Overall, this project highlights the importance of feature engineering, model selection, and hyperparameter tuning in building accurate prediction systems. With further improvements, such as integrating real-time flight data and advanced models like XGBoost or LightGBM, this system can be scaled into a robust real-world application.
