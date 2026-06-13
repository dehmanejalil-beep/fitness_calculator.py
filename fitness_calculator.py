import streamlit as st 
st.set_page_config(page_title="Fitness and macros Calculator")

st.title("smart calorie and macro calculator")
st.write("Welcome! to your fitness calculator customized to help you for planing to build muscels and reach your target ")
st.write("---")


st.subheader("enter your fitness data :")

col1, col2 = st.columns(2)

with col1 :
    weight = st.number_input("current wieght (Kg) :" ,min_value=30.0 , max_value=150.0 , value=70.0 , step=0.5)
    hieght = st.number_input("hieght (cm) :" , min_value=100.0 , max_value=250.0 , value=175.0 , step=1.0)

with col2 :
    age = st.number_input("age (yo) :" ,min_value=10 , max_value=100 , value=22 , step=1)
    gender = st.selectbox("gender :" , ["male" ,"female"])

st.write("---")
activity = st.selectbox(
    "determine your physical activity level :",
    [
    "idle (permanent siting / no exercises )",
    "light activity ( light exercises 1-3 days in week )",
    "average activity (moderate exercises 3-5 daus in week )",
    "Very high activity (uphill exercises 6-7 days in week)",
    ]
)

if gender == "male" :
    bmr = (10 * weight) + (6.25 * hieght) - (5 * age) + 5
    st.success(f"your bmr : {bmr}")
else :
    bmr = (10 * weight) + (6.25 * hieght) - (5 * age) - 161
    st.success(f"your bmr : {bmr}")
st.write("---")


if "idle" in activity :
    activity_factor = 1.2

elif "light" in activity :
    activity_factor = 1.375

elif "average" in activity :
    activity_factor = 1.55

elif "Very high" in activity :
    activity_factor = 1.725 

maintenance_calories = bmr * activity_factor 


st.subheader("Determine your sport goal currently :")

goal = st.radio(
    "What do you want to do with your body right now!?",
    ["Bulking" , "Cutting"],
)
if goal == "Bulking" :
    target_calories = maintenance_calories + 300
    protien_g = weight * 1.6
    fat_g = (target_calories * 0.22 )/ 9
    carbs_g = (target_calories - ((protien_g * 4) + (fat_g * 9)))/ 4 

else :
    target_calories = maintenance_calories - 500 

    protien_g = weight * 2.4
    fat_g = (target_calories * 0.20 )/ 9
    carbs_g = (target_calories - ((protien_g * 4) + (fat_g * 9))) / 4 
     
st.write("")
st.success(f"your daily calories to reach your goal: **{int(target_calories)}calorie**")
st.write("---")

st.write("### Daily mocros breakdown (Macros) :")
m_col1, m_col2, m_col3 = st.columns(3)

with m_col1 :
    st.metric(label="Protien",value=f"{int(protien_g)}g")

with m_col2 :
    st.metric(label="Carbs",value=f"{int(carbs_g)}g")

with m_col3 :
    st.metric(label="Fats",value=f"{int(fat_g)}g")

if goal == "Bulking" :
    st.info("Note! : these nutritional values are the bare minimum needed to bulking")
elif goal == "Cutting" :
    st.info("Note! : these nutritional values are the bare minimum needed to cutting")

st.info("Advice of developer : to reach 80Kg of muscles, focus on consuming the quantity of protien writen upthere daily with a good resistance exercises")
