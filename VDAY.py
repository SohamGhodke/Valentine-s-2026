import streamlit as st
import time
import random

# ---------------- PAGE CONFIG ----------------

st.set_page_config(page_title="KBC Love Edition", layout="centered")

# ---------------- REAL KBC STYLE ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#ff758f,#001d3d);
}

.card {
    background: rgba(0,0,0,0.85);
    padding:40px;
    border-radius:20px;
    margin-top:40px;
}

h1,h2,h3 {
    color:white !important;
    text-align:center;
}

.kbc-btn button {
    width:100%;
    height:80px;
    font-size:18px;
    border-radius:15px;
    border:2px solid #00b4d8;
    background:#001d3d;
    color:white;
}

.kbc-btn button:hover {
    background:#003566;
}

.selected button {
    background:#00b4d8 !important;
    color:black !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------

if "stage" not in st.session_state:
    st.session_state.stage="intro"

if "q_index" not in st.session_state:
    st.session_state.q_index=0

if "locked" not in st.session_state:
    st.session_state.locked=False

if "selected" not in st.session_state:
    st.session_state.selected=None

# shuffle once
if "questions" not in st.session_state:

    questions=[
        {
            "question":"Where did we first go out together? (trick question)",
            "options":["Jamjar","Walk across meadows","Brewdog","Estate with Poorva"],
            "answer":"Jamjar"
        },
        {
            "question":"When did we start dating?",
            "options":["5th May 2023","3rd May 2023","4th May 2023","4th May 2024"],
            "answer":"4th May 2023"
        },
        {
            "question":"Our favorite thing to do?",
            "options":["Ghoomi Ghoomi","Estate wala garden","Katty's","Gaurav"],
            "answer":"Ghoomi Ghoomi"
        },
        {
            "question":"Favorite nickname",
            "options":["Sunflowew","Wasmalai","Kakdu","Chonk"],
            "answer":"Sunflowew"
        }
    ]

    for q in questions:
        random.shuffle(q["options"])

    st.session_state.questions=questions

questions=st.session_state.questions

# ---------------- TYPING EFFECT ----------------

def typing(text):
    box=st.empty()
    out=""
    for c in text:
        out+=c
        box.markdown(f"### {out}")
        time.sleep(0.015)

# ---------------- CARD ----------------

st.markdown('<div class="card">', unsafe_allow_html=True)

# ---------------- INTRO ----------------

if st.session_state.stage=="intro":

    st.title("💙 Kaun Banega Girlfriend Champion 💙")

    typing("Valentine's Special Edition ❤️")

    if st.button("🎬 START"):
        st.session_state.stage="game"
        st.rerun()

# ---------------- GAME ----------------

elif st.session_state.stage=="game":

    if st.session_state.q_index<len(questions):

        q=questions[st.session_state.q_index]

        typing(f"Question {st.session_state.q_index+1}: {q['question']}")

        cols=st.columns(2)

        for i,opt in enumerate(q["options"]):

            with cols[i%2]:

                selected_class="selected" if st.session_state.selected==opt else "kbc-btn"

                if st.button(opt,key=f"{opt}_{i}"):
                    st.session_state.selected=opt
                    st.rerun()

        if st.session_state.selected:

            st.write(f"Selected: **{st.session_state.selected}**")

            if not st.session_state.locked:

                if st.button("🔒 Lock kiya jaye?"):
                    st.session_state.locked=True
                    st.rerun()

            else:

                for i in range(3,0,-1):
                    st.markdown(f"## ⏳ {i}")
                    time.sleep(1)

                if st.session_state.selected==q["answer"]:
                    st.success("Sahi Jawab! 🎉")
                else:
                    st.error("Galat Jawab but I still LO ❤️")

                if st.button("Next ➡️"):
                    st.session_state.q_index+=1
                    st.session_state.locked=False
                    st.session_state.selected=None
                    st.rerun()

    else:
        st.session_state.stage="final"
        st.rerun()

# ---------------- FINAL ----------------

elif st.session_state.stage=="final":

    typing("Final Round ❤️")
    time.sleep(1)
    typing("Will you be valentine? 💌")

    col1,col2=st.columns(2)

    with col1:
        y1=st.button("Yes")

    with col2:
        y2=st.button("yessss but louderrrrr")

    if y1 or y2:
        st.balloons()
        typing("Congratulations! Aap jeet te ho ek legendary, talented, smart, sexy Husband! ❤️🔥")

st.markdown('</div>', unsafe_allow_html=True)

