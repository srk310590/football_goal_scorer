import streamlit as st
from dotenv import load_dotenv
load_dotenv(override=True)
from openai import OpenAI
openai = OpenAI()


def find_total_goals(message):
    response = openai.chat.completions.create(
        model="gpt-4.1-mini",
        messages=message
    )
    return response.choices[0].message.content

"""
Main function to define and run the Streamlit application.
"""
# Configure the page with a title and icon
st.set_page_config(page_title="Goal Scorer Finder", page_icon="⚽")

# Set the main title of the app
st.title("⚽ Footballer Goal Scorer Finder")
st.write("Enter the name of a footballer to see their total career goals.")


# Create a text input widget for the user to enter a name
player_name_input = st.text_input(
    "Enter a footballer's name:",
    "Cristiano Ronaldo",  # Default value
    help="Try names like Lionel Messi, Kylian Mbappé, etc."
)

# Create a list of messages in the familiar OpenAI format

messages = [{"role": "user", 
             "content": "Find how many goals has the player {player_name_input} scored in his career. \
                Only respond with the number and dont add any text. \
                If you do not know the details, reply with -1".format(player_name_input=player_name_input)
             }]


# Process the input when the user provides a name
if player_name_input:

    goals = find_total_goals(messages)
    # Check if the standardized name is in our data
    if goals != -1:
         #formatted_name in footballer_data:
        #goals = footballer_data[formatted_name]
        st.success(f"### **{player_name_input}** has scored **{goals}** goals! 🎉")
    else:
        # If the name is not found, show a warning
        st.warning(f"Sorry, we don't have the data for '{player_name_input}'.")
        
