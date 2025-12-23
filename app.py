import streamlit as st
# import pandas as pd
# import pickle
# import numpy as np
# import re


# model = pickle.load(open("model.pkl", "rb"))
# label_encoders = pickle.load(open("encoders.pkl", "rb"))

# st.title("✈️ Flight Price Prediction App")


# # Sidebar Controls

# st.sidebar.header("Navigation")
# show_dataset = st.sidebar.checkbox("📄 View Dataset")
# show_model_info = st.sidebar.checkbox("📊 View Model Accuracy")
# show_encoders = st.sidebar.checkbox("🔤 View Encoders")


# # Show Dataset

# if show_dataset:
#     st.subheader("📄 Dataset Preview")
#     business = pd.read_csv("business.csv")
#     economy = pd.read_csv("economy.csv")
#     business["class"] = "Business"
#     economy["class"] = "Economy"
#     df = pd.concat([business, economy], ignore_index=True)
#     st.dataframe(df)


# # Show Model Accuracy

# if show_model_info:
#     st.subheader("📊 Model Accuracy (R² Score)")
#     try:
#         with open("score.txt", "r") as f:
#             score = f.read()
#         st.info(f"Model R² Score: **{score}**")
#     except:
#         st.warning("No accuracy score found. Save accuracy in score.txt")


# # Show Encoders

# if show_encoders:
#     st.subheader("🔤 Label Encoders")
#     for col, enc in label_encoders.items():
#         st.write(f"**{col}** → {list(enc.classes_)}")

# # User Inputs

# st.header("Fill Flight Details")

# airline = st.selectbox("Airline", ["Indigo", "Air India", "SpiceJet", "GoAir", "Vistara"])
# class_type = st.selectbox("Class", ["Economy", "Business"]) 
# from_airport = st.text_input("From Airport ")
# to_airport = st.text_input("To Airport")
# stop = st.selectbox("Number of Stops", ["non-stop", "1 stop", "2 stops"])
# dep_time = st.time_input("Departure Time")
# arr_time = st.time_input("Arrival Time")
# time_taken = st.text_input("Flight Duration (e.g. 2h 30m)")
# date = st.date_input("Flight Date")


# # Convert Inputs

# dep_minutes = dep_time.hour * 60 + dep_time.minute
# arr_minutes = arr_time.hour * 60 + arr_time.minute

# # Duration parsing
# try:
#     h = int(re.search(r'(\d+)h', time_taken).group(1)) if "h" in time_taken else 0
#     m = int(re.search(r'(\d+)m', time_taken).group(1)) if "m" in time_taken else 0
# except:
#     h, m = 0, 0
# duration = h * 60 + m

# stop_map = {"non-stop": 0, "1 stop": 1, "2 stops": 2}
# stop_num = stop_map.get(stop, 0)

# day = date.day
# month = date.month
# year = date.year
# dep_hour = dep_minutes // 60
# arr_hour = arr_minutes // 60


# input_df = pd.DataFrame({
#     "airline": [airline],
#     "class": [class_type],  # include class
#     "dep_time": [dep_minutes],
#     "from": [from_airport],
#     "time_taken": [duration],
#     "stop": [stop_num],
#     "arr_time": [arr_minutes],
#     "to": [to_airport],
#     "day": [day],
#     "month": [month],
#     "year": [year],
#     "dep_hour": [dep_hour],
#     "arr_hour": [arr_hour]
# })


# for col in ["airline", "from", "to", "class"]:
#     le = label_encoders[col]
#     if input_df[col][0] not in le.classes_:
#         le.classes_ = np.append(le.classes_, input_df[col][0])
#     input_df[col] = le.transform(input_df[col])

# expected_columns = [
#     "airline", "class", "dep_time", "from", "time_taken",
#     "stop", "arr_time", "to", "day", "month", "year",
#     "dep_hour", "arr_hour"
# ]
# input_df = input_df[expected_columns]


# if st.button("Predict Price"):
#     prediction = model.predict(input_df)
#     st.success(f"💰 Predicted Flight Price: ₹{int(prediction[0])}")



import streamlit as st
import pandas as pd
import pickle
import numpy as np
import re


# Load model and encoders
model = pickle.load(open("model.pkl", "rb"))
label_encoders = pickle.load(open("encoders.pkl", "rb"))


# Sidebar Controls

st.sidebar.header("Navigation")
show_dataset = st.sidebar.checkbox("📄 View Dataset")
show_model_info = st.sidebar.checkbox("📊 View Model Accuracy")
show_encoders = st.sidebar.checkbox("🔤 View Encoders")


# Show Dataset

if show_dataset:
    st.subheader("📄 Dataset Preview")
    business = pd.read_csv("business.csv")
    economy = pd.read_csv("economy.csv")
    business["class"] = "Business"
    economy["class"] = "Economy"
    df = pd.concat([business, economy], ignore_index=True)
    st.dataframe(df)


# Show Model Accuracy

if show_model_info:
    st.subheader("📊 Model Accuracy (R² Score)")
    try:
        with open("score.txt", "r") as f:
            score = f.read()
        st.info(f"Model R² Score: **{score}**")
    except:
        st.warning("No accuracy score found. Save accuracy in score.txt")


# Show Encoders

if show_encoders:
    st.subheader("🔤 Label Encoders")
    for col, enc in label_encoders.items():
        st.write(f"**{col}** → {list(enc.classes_)}")

# Initialize session_state variables
if "page" not in st.session_state:
    st.session_state.page = "input"
if "prediction" not in st.session_state:
    st.session_state.prediction = None

# ------------------ INPUT PAGE ------------------
if st.session_state.page == "input":
    st.title("✈️ Flight Price Prediction ")
    st.header("Fill Flight Details")

    airline = st.selectbox("Airline", ["Indigo", "Air India", "SpiceJet", "GoAir", "Vistara"])
    class_type = st.selectbox("Class", ["Economy", "Business"]) 
    from_airport = st.text_input("From Airport")
    to_airport = st.text_input("To Airport")
    stop = st.selectbox("Number of Stops", ["non-stop", "1 stop", "2 stops"])
    dep_time = st.time_input("Departure Time")
    arr_time = st.time_input("Arrival Time")
    time_taken = st.text_input("Flight Duration (e.g. 2h 30m)")
    date = st.date_input("Flight Date")

    # Convert inputs
    dep_minutes = dep_time.hour*60 + dep_time.minute
    arr_minutes = arr_time.hour*60 + arr_time.minute

    try:
        h = int(re.search(r'(\d+)h', time_taken).group(1)) if "h" in time_taken else 0
        m = int(re.search(r'(\d+)m', time_taken).group(1)) if "m" in time_taken else 0
    except:
        h, m = 0, 0
    duration = h*60 + m

    stop_map = {"non-stop":0,"1 stop":1,"2 stops":2}
    stop_num = stop_map.get(stop,0)

    day = date.day
    month = date.month
    year = date.year
    dep_hour = dep_minutes // 60
    arr_hour = arr_minutes // 60

    input_df = pd.DataFrame({
        "airline":[airline],
        "class":[class_type],
        "dep_time":[dep_minutes],
        "from":[from_airport],
        "time_taken":[duration],
        "stop":[stop_num],
        "arr_time":[arr_minutes],
        "to":[to_airport],
        "day":[day],
        "month":[month],
        "year":[year],
        "dep_hour":[dep_hour],
        "arr_hour":[arr_hour]
    })

    for col in ["airline","from","to","class"]:
        le = label_encoders[col]
        if input_df[col][0] not in le.classes_:
            le.classes_ = np.append(le.classes_, input_df[col][0])
        input_df[col] = le.transform(input_df[col])

    expected_columns = ["airline","class","dep_time","from","time_taken",
                        "stop","arr_time","to","day","month","year",
                        "dep_hour","arr_hour"]
    input_df = input_df[expected_columns]

    # Predict Button
    if st.button("Predict Price"):
        st.session_state.prediction = int(model.predict(input_df)[0])
        st.session_state.page = "output"
        st.rerun()

# ------------------ OUTPUT PAGE ------------------
elif st.session_state.page == "output":
    st.title("✈️ Flight Price Prediction Result")

    if st.session_state.prediction is not None:
        st.success(f"💰 Predicted Flight Price: ₹{st.session_state.prediction}")
    else:
        st.info("No prediction found. Please go back and fill the flight details.")

    if st.button("Predict Another Flight"):
        st.session_state.page = "input"
        st.session_state.prediction = None
        st.rerun()
