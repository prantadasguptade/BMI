import streamlit as st
from openai import OpenAI
NVIDIA_API_KEY=st.secrets["NVIDIA_API_KEY"]

client = OpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = NVIDIA_API_KEY
)



st.title("Your Personal Ai BMI Companion")
name = st.text_input("Enter your name: ")
age = st.number_input("Enter your age: ")
ht = st.slider("Select your height in meters", 1.0, 2.5, 1.75)
wt = st.number_input("Enter your weight in kilograms: ")
Food_choice = st.radio("Pick one:", ["Italian", "Japanese", "Mexican", "Indian", "French","Chinese","other"])
if Food_choice == "other":
    Food_choice = st.text_input("Please specify your food choice:")
bmi = wt / (ht ** 2)
st.header(f"Hello, {name}! Your BMI is {bmi:.2f}")
prompt = (f"Tell BMI is Healthy or Unhealthy , Act as a persomal Ai nutritionist and provide a personalized diet plan for a {age} year old person with a BMI of {bmi:.2f} . Give answer in bullet points under 150 words and food choice is {Food_choice}. ")
st.write("your BMI is calculated but you can check the box to get a personalized diet plan.")


if st.checkbox("Get Personalized Diet Plan"):
    st.write("Generating your personalized diet plan...")
    response = client.chat.completions.create(
        model="nvidia/nemotron-3-nano-omni-30b-a3b-reasoning",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    st.write(response.choices[0].message.content)
