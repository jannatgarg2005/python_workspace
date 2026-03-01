
import streamlit as st
import joblib
import numpy as np
import pandas as pd

scaler = joblib.load("scaler.pkl")
model = joblib.load("model.pkl")

st.title("🚗  Car Budget Estimator")
st.divider()

st.write("""This app estimates an ideal car purchase budget for a customer 
based on their age, salary, and net worth, and recommends similar cars.""")

age = st.number_input("Enter the age", min_value=18, max_value=90, value=40, step=1)
salary = st.number_input("Enter the salary (INR)", min_value=0, max_value=10**14, step=5000, value=50000)
networth = st.number_input("Enter the net worth (INR)", min_value=0, max_value=10**13, step=10000, value=1000000)

st.subheader("🎛️ Customize Your Budget Influence")
salary_weight = st.slider("How much should salary influence your budget?", 0, 100, 60)
networth_weight = 100 - salary_weight
st.write(f"➡️ Salary Weight: {salary_weight}% | Net Worth Weight: {networth_weight}%")

affordability_score = (salary_weight * salary + networth_weight * (networth / 12)) / 100
X = [age, networth, affordability_score]

calculatebutton = st.button("Calculate")
st.divider()

if "predicted_price" not in st.session_state:
    st.session_state.predicted_price = None
    st.session_state.recommended = pd.DataFrame()

if calculatebutton:
    st.balloons()
    X_array = scaler.transform([np.array(X)])
    prediction = model.predict(X_array)
    predicted_price = prediction[0][0]

    st.session_state.predicted_price = predicted_price
    st.success(f"🧮 Estimated Car Purchase Budget ₹{predicted_price:,.2f}")
    st.write("Advice: Consider cars in a similar price range below.")

    car_data = pd.DataFrame({
        "Car Model": ['Hyundai Alcazar', 'BYD Atto-3', 'Kia Carens-Clavis EV', 'Jeep Compass', 'Hyundai Creta Electric', 'Hyundai Creta', 'Hyundai Creta N Line', 'Tata Curvv EV', 'Tata Curvv', 'Maruti Suzuki Grand Vitara', 'Tata Harrier EV', 'MG Hector', 'MG Hector Plus', 'Toyota Hilux', 'Toyota Innova Crysta', 'Toyota Innova Hycross', 'Maruti Suzuki Invicto', 'Skoda Kushaq', 'Jeep Merdian', 'Mahindra Scorpio N', 'Kia Seltos', 'Volkswagen Taigun', 'Mahindra Thar Roxx', 'Hyundai Tucson', 'Toyota Urban Cruiser Hyryder', 'Volkswagen Virtus', 'Mahindra XUV700', 'MG ZS EV'],
        "Price": [1499000, 2499000, 1799000, 18990000, 1799000, 1111000, 1693000, 1749000, 1000000, 1142000, 2149000, 1425000, 1774000, 3040000, 1999000, 1994000, 2551000, 1099000, 2499000, 1399000, 1119000, 1180000, 1299000, 2927000, 1134000, 1156000, 1449000, 1550000],
        "Image": ['cars_image1/alcazar-exterior-right-front-three-quarter-23.avif', 'cars_image1/atto-3-exterior-right-front-three-quarter-104.avif', 'cars_image1/carens-clavis-ev-exterior-left-front-three-quarter-2.avif', 'cars_image1/compass-exterior-right-front-three-quarter-83.webp', 'cars_image1/creta-ev-exterior-right-front-three-quarter-14.webp', 'cars_image1/creta-exterior-right-front-three-quarter-5.webp', 'cars_image1/creta-n-line-exterior-right-front-three-quarter-26.avif', 'cars_image1/curvv-ev-exterior-right-front-three-quarter-7.webp', 'cars_image1/curvv-exterior-right-front-three-quarter-15.webp', 'cars_image1/grand-vitara-exterior-right-front-three-quarter-4.avif', 'cars_image1/harrier-ev-exterior-right-front-three-quarter-18.avif', 'cars_image1/hector-exterior-right-front-three-quarter-86.webp', 'cars_image1/hector-plus-exterior-right-front-three-quarter-14.webp', 'cars_image1/hilux-exterior-right-front-three-quarter-43.avif', 'cars_image1/innova-crysta-exterior-right-front-three-quarter-2.webp', 'cars_image1/innova-hycross-exterior-right-front-three-quarter-73.webp', 'cars_image1/invicto-exterior-right-front-three-quarter-69.webp', 'cars_image1/kushaq-exterior-right-front-three-quarter-3.webp', 'cars_image1/meridian-exterior-right-front-three-quarter-11.webp', 'cars_image1/scorpio-n-exterior-right-front-three-quarter-77.webp', 'cars_image1/seltos-exterior-right-front-three-quarter-3.webp', 'cars_image1/taigun-exterior-right-front-three-quarter-5.avif', 'cars_image1/thar-roxx-exterior-right-front-three-quarter-25.webp', 'cars_image1/tucson-exterior-right-front-three-quarter-7.webp', 'cars_image1/urban-cruiser-hyryder-right-front-three-quarter.avif', 'cars_image1/virtus-exterior-right-front-three-quarter-10.avif', 'cars_image1/xuv700-exterior-right-front-three-quarter-4.webp', 'cars_image1/zs-ev-exterior-right-front-three-quarter-69.webp']
    })

    recommended = car_data[car_data["Price"].between(predicted_price - 150000, predicted_price + 150000)]
    st.session_state.recommended = recommended

if st.session_state.predicted_price:
    recommended = st.session_state.recommended.copy()

    st.subheader("🚘 Recommended Cars:")
    sort_by = st.selectbox("Sort recommended cars by",
                           ["Price: Low to High", "Price: High to Low",
                            "Model (A-Z)", "Model (Z-A)"])

    if sort_by == "Price: Low to High":
        recommended = recommended.sort_values(by="Price", ascending=True)
    elif sort_by == "Price: High to Low":
        recommended = recommended.sort_values(by="Price", ascending=False)
    elif sort_by == "Model (A-Z)":
        recommended = recommended.sort_values(by="Car Model", ascending=True)
    elif sort_by == "Model (Z-A)":
        recommended = recommended.sort_values(by="Car Model", ascending=False)

    if not recommended.empty:
        num_cols = 3  # number of cars per row

        # loop through cars in chunks of num_cols
        for i in range(0, len(recommended), num_cols):
            cols = st.columns(num_cols, gap="large")
            chunk = recommended.iloc[i: i + num_cols]

            for col, (_, row) in zip(cols, chunk.iterrows()):
                with col:
                    st.image(row["Image"], use_container_width=True)
                    st.markdown(f"**{row['Car Model']}**")
                    st.caption(f"₹{row['Price']:,}")
    else:
        st.info("No matching cars found in this price range.")

else:
    st.info("Please enter your details and click the Calculate button.")




