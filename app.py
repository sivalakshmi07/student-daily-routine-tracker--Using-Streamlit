import streamlit as st

st.title("student daily routine tracker")
st.header("welcome students!")
st.write("This page shows your daily routine.")

st.subheader("Today's schedule")
st.text("Here is your planned schedule for today:")
st.markdown("""
- 7:00 AM - wake up
- 8:00 AM - breakfast
- 9:00 AM - attend ai and ml session
- 12:00 AM - lunch """)

#4. interactive selection student name
st.subheader("Student info")
name=st.text_input("Enter ur name:","Siva")

# 5 message
st.write(f"Hello **{name}**,hope you have a productive day!")

# 6  small note/caption
st.caption(f"App Created by {name}")

#basic details
st.header("1.basic st info")
name=st.text_input("Enter full name:")
roll=st.text_input("Roll num")
age=st.number_input("ur age:",min_value=16, max_value=40)


#event selection
st.header("2.Event participationpreferences")
event=st.selectbox(
    "choose event u wanna participate:",
    ["coding hackathon","robotics race","poster design","dance comp"])

workshops=st.multiselect(
    "select workshops u r interested in:",
    ["Ai basics","python","robotics","digital art"])





#food &timing
st.header("3. food &timing")
food=st.radio(
    "select ur food reference :",
    ["veg","non","vegan"])

#arrival=st.time_input("Select arrival time:",time(10,0))
#event_date=st.date_input("choose ur attending date:",date.today())


#additional info
st.header("5. upload st id card")
uploaded_file=st.file_uploader("upload your st id png jpeg )", type=["png","jpg"])
if uploaded_file:
    st.image(uploaded_file,width=250,caption="uploaded")

#submission
st.header("6.Submit Your Registration")

if st.button("Submit Registration"):
    if name and roll:
        st.success(f"Registration submitted successfully! ")
        st.write("### Your Summary:")
        st.write(f"**Name:** {name}")
        st.write(f"**Roll Number:** {roll}")
        st.write(f"**Event Chosen:** {event}")
        st.write(f"**Workshops Selected:** {', '.join(workshops) if workshops else 'None'}")
        st.write(f"**Food Preference:** {food}")
     #   st.write(f"**Event Date:** {event_date}")
        st.write(f"**Arrival Time:** {arrival}")
        st.write(f"**Accommodation Needed:** {'Yes' if need_accommodation else 'No'}")
        st.write(f"**Comments:** {comments if comments else 'No extra comments'}")
    else:
        st.error("Please fill at least your Name and Roll Number before submitting.")


