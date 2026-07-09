import streamlit as st
from PIL import Image
import time
#python -m streamlit run demo.py


#title
st.title("Hello World !!!")

#Header and Subheader
st.header("This is a header")
st.subheader("This is a subheader")

#Text
st.text("Heyyaaaa.... i'm Dhruti nice to meet you  hihi")


#success,Info,warning,error
st.success("Success")
st.info("Information")
st.warning("Warning")
st.error("Error")

#Write
st.write("Hello My Name is Dhruti......hahahha")
st.write(range(10))

#Display Image
img = Image.open("LML.jpg")

st.image(img,width=200)


#Checkbox

if st.checkbox("Show/Hide"):
    st.text("Showing the widget")


#Radio Button

status = st.radio("Select Gender:",('Male','Female'))

if (status == 'Male'):
    st.success("Male")
else :
    st.success("Female")


#Selection Box

hobby = st.selectbox("Hobbies",['Singing','Dancing','Reading','sports'])

st.write("Your hobby is:",hobby)

#Multi - Selectbox


hobby = st.multiselect("Hobbies",['Singing','Dancing','Reading','sports'])

st.write("You selected",len(hobby), 'hobby')


#Button

st.button("Click me for no reason")


if(st.button("About:")):
    st.text("Welcome to Akash Technolabs...")



#Text Input

name = st.text_input("Enter Your name","Type Here...")

if(st.button('Submit')):
    result = name.title()
    st.success(result)



namee = st.text_input("Enter Name")
print(namee)

if(st.button("ClickMe")):
    st.title(namee)

#Odd-even 


no1 = st.text_input("Enter No")


if(st.button("PinchMe")):
    if int(no1) % 2 == 0:
        st.title("No is Even")
    else :
        st.title("No is Odd")


#Slider



level = st.slider("Select the level",1,5)

st.text('Selected: {}' .format(level))


#Image/Audio/Video


#st.image("image1.jpg")

#st.audio("Audio.ogv")

#st.video("Video.mp4")


#Input widgets


st.number_input('Pick a number',0,10)
st.text_input('Email addresss')
st.date_input('Date of Birth')
st.time_input('School time')
st.text_area('Description')
st.file_uploader('Upload a photo')
st.color_picker('Choose your fav color')



#Display progress and status with Streamlit

st.balloons()
st.subheader("Progress Bar")
st.progress(10)

st.subheader("Wait the execution")

with st.spinner('Wait for it....'):
    time.sleep(10)



#Sum



st.title('Sum of Numbers')

n1 = st.number_input("Enter n1")
n2 = st.number_input("Enter n2")
ans = n1 + n1

if(st.button('Calculate Sum')):
    st.text("Sum is {}" .format(ans))



#Mini Calculator


st.title('Mini Calculator')

number1 = st.number_input("Enter no 1")
number2 = st.number_input("Enter no 2")

col1,col2,col3,col4 = st.columns(4)

with col1:
    Sum = st.button('Sum')


with col2:
    Sub = st.button('Sub')

with col3:
    Mul = st.button('Mul')

with col4:
    Div = st.button('Div')


if Sum:
    ans = number1 + number2
    st.text("Sum is {}.".format(ans))


if Sub:
    ans = number1 - number2
    st.text("Sub is {}.".format(ans))



if Mul:
    ans = number1 * number2
    st.text("Multiplication is {}.".format(ans))


if Div:
    ans = number1 / number2
    st.text("Division is {}.".format(ans))








#Mini Calculator using Radio Button


st.title('Mini Calculator')

numberr1 = st.number_input("Enter number 1")
numberr2 = st.number_input("Enter number 2")

action = st.radio('Select your action:',('Summ','Subb','Mull','Divv'),horizontal=True)


if (action == 'Summ'):
    anss = numberr1 + numberr2
    st.success("Sum is {}.".format(anss))


if (action == 'Subb'):
    anss = numberr1 - numberr2
    st.success("Sub is {}.".format(anss))



if (action == 'Mull'):
    anss = numberr1 * numberr2
    st.success("Multiplication is {}.".format(anss))


if (action == 'Divv'):
    anss = numberr1 / numberr2
    st.success("Division is {}.".format(anss))
