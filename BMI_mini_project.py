# import the streamlit library 
import streamlit as st 

# give a title to our app 
st.title('Welcome to BMI Calculator') 
st.subheader('Calculate your BMI here easily')

# TAKE WEIGHT INPUT in kgs 
weight = st.number_input("Enter your weight (in kgs)") 

# TAKE HEIGHT INPUT 
# radio button to choose height format 
status = st.radio('Select your height format: ', ('cms', 'meters', 'feet'))

if status == 'cms':
    height = st.number_input('Centimeters')
    try:
        bmi = weight / ((height / 100) ** 2)
    except:
        st.text("Enter some value of height")

elif status == 'meters':
    height = st.number_input('Meters')
    try:
        bmi = weight / (height ** 2)
    except:
        st.text("Enter some value of height")

else:  # feet input (e.g. 5ft10)
    height_input = st.text_input('Enter height (e.g. 5ft10 or 6ft)')
    
    def parse_height(h):
        h = h.lower().replace(" ", "")
        if "ft" in h:
            parts = h.split("ft")
            ft = float(parts[0])
            inch = float(parts[1].replace("in", "") or 0)
            return (ft * 12 + inch) * 0.0254
        return None

    height_m = parse_height(height_input)
    try:
        bmi = weight / (height_m ** 2) if height_m else None
    except:
        bmi = None

# CALCULATE BMI BUTTON
if st.button('Calculate BMI'):
    if not weight or not (status in ['cms', 'meters', 'feet']):
        st.warning("Please enter all required details.")
    elif bmi is None:
        st.warning("Invalid height input.")
    else:
        st.text(f"Your BMI Index is {bmi:.2f}")

        # INTERPRETATION
        if bmi < 16:
            st.error("You are Extremely Underweight")
        elif bmi < 18.5:
            st.warning("You are Underweight")
        elif bmi < 25:
            st.success("Healthy")
        elif bmi < 30:
            st.warning("Overweight")
        else:
            st.error("Extremely Overweight")
