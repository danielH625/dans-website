import streamlit as st

st.title("NCL Fall 2026 Overview")
st.write(
    ">NCL prohibits public facing writeups of their challenges. This will be just a general overview along with my score card"
)

st.divider()

# -- GAME OVERVIEW --
st.subheader("Overview")
st.write("""
         The NCL CTF was broken into three phases: Practice Game, Individual Game, and Team Game. All three contained very similar categories, such as Open Source Intelligence, Cryptography, Password Cracking, Log Analysis, Network Traffic Analysis, Forensics, Web Exploitation, Scanning and Reconnaissance, and Enumeration and Exploitation. As you progress through the various games, the difficulty increases, with the Team Game being the most challenging.
         """)
st.write("""
         I had a really fun time this year. For the Individual Game, I scored higher than I ever have before, placing 48th out of 5,968 students and 4th out of 182 students at SANS. Also, given its increasing popularity and usage, I built a whole home lab using Valhuntir to test its effectiveness at solving problems. The CLI was really cool, allowing you to create case files and add evidence, making it very easy to find various files on the system. It also gave me access to a wide range of tools, including everything on SIFT, REMnux, Kali, and a Windows machine.
         """)
st.write("""
         NCL did a great job this year producing fun challenges that keep you on your toes. They always surprise me with how hard some of the challenges are. I enjoy all the research and work that those challenges require. Every year, I walk away having learned new things, new tools, and new approaches.
         """)

st.divider()

# -- INDIVIDUAL SCOUTING REPORT --
st.subheader("Individual Game Scouting Report")
st.write("**Click the button below:**")
st.link_button(
    "Individual Score Report", "https://cyberskyline.com/report/13E6YK05J9VR"
)

# -- TEAM SCOUTING REPORT --
st.subheader("**Team Game Scouting Report**")
st.write("Click the button below:")
st.link_button("Team Score Report", "https://cyberskyline.com/report/M6XEN4BGNMB6")

st.divider()
