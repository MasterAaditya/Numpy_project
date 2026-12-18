
import streamlit as st
import numpy as np

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="Tic Tac Toe",
    page_icon="🎮",
    layout="centered"
)

# ---------------------------------
# CUSTOM CSS
# ---------------------------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #141E30, #243B55);
    color: white;
}

.title {
    text-align: center;
    font-size: 55px;
    font-weight: 900;
    color: #00E5FF;
    margin-bottom: 0px;
}

.subtitle {
    text-align: center;
    color: #B0BEC5;
    font-size: 18px;
    margin-bottom: 30px;
}

.stButton > button {
    width: 100%;
    height: 100px;
    border-radius: 15px;
    border: 2px solid #00E5FF;
    background-color: #1E293B;
    color: white;
    font-size: 45px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #334155;
    border-color: #FFD700;
    color: #FFD700;
}

.score-box {
    background-color: #1E293B;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #475569;
}

.score {
    font-size: 35px;
    font-weight: bold;
    color: #00E5FF;
}

.player {
    font-size: 18px;
    color: #CBD5E1;
}

.status {
    text-align: center;
    font-size: 25px;
    font-weight: bold;
    padding: 15px;
    background-color: #1E293B;
    border-radius: 12px;
    margin: 20px 0px;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# INITIALIZE SESSION STATE
# ---------------------------------

if "board" not in st.session_state:
    st.session_state.board = np.zeros((3, 3), dtype=int)

if "current" not in st.session_state:
    st.session_state.current = 1

if "winner" not in st.session_state:
    st.session_state.winner = None

if "scores" not in st.session_state:
    st.session_state.scores = {"X": 0, "O": 0, "DRAW": 0}


# ---------------------------------
# CHECK WINNER FUNCTION
# ---------------------------------

def check_winner(b):

    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return "X"

    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return "O"

    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return "X"

    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return "O"

    if np.all(b != 0):
        return "DRAW"

    return None


# ---------------------------------
# RESET GAME FUNCTION
# ---------------------------------

def new_game():

    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.winner = None


def reset_score():

    st.session_state.scores = {"X": 0, "O": 0, "DRAW": 0}
    new_game()


# ---------------------------------
# GAME MOVE FUNCTION
# ---------------------------------

def make_move(row, col):

    if st.session_state.winner is not None:
        return

    board = st.session_state.board

    if board[row, col] != 0:
        return

    current = st.session_state.current

    board[row, col] = current

    result = check_winner(board)

    if result is not None:

        st.session_state.winner = result

        if result == "DRAW":
            st.session_state.scores["DRAW"] += 1

        else:
            st.session_state.scores[result] += 1

    else:

        st.session_state.current *= -1


# ---------------------------------
# GAME TITLE
# ---------------------------------

st.markdown(
    '<div class="title">⭕ TIC TAC TOE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Challenge Your Friend & Win the Game!</div>',
    unsafe_allow_html=True
)


# ---------------------------------
# SCORE BOARD
# ---------------------------------

st.markdown("## 🏆 Score Board")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(f"""
    <div class="score-box">
        <div class="player">Player X ❌</div>
        <div class="score">{st.session_state.scores['X']}</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="score-box">
        <div class="player">Draw 🤝</div>
        <div class="score">{st.session_state.scores['DRAW']}</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="score-box">
        <div class="player">Player O ⭕</div>
        <div class="score">{st.session_state.scores['O']}</div>
    </div>
    """, unsafe_allow_html=True)


# ---------------------------------
# GAME STATUS
# ---------------------------------

st.markdown("## 🎮 Game Arena")

if st.session_state.winner == "X":

    message = "🎉 Player X Wins!"

elif st.session_state.winner == "O":

    message = "🎉 Player O Wins!"

elif st.session_state.winner == "DRAW":

    message = "🤝 Match Draw!"

elif st.session_state.current == 1:

    message = "❌ Player X's Turn"

else:

    message = "⭕ Player O's Turn"


st.markdown(
    f'<div class="status">{message}</div>',
    unsafe_allow_html=True
)


# ---------------------------------
# TIC TAC TOE BOARD
# ---------------------------------

board = st.session_state.board

symbols = {
    0: " ",
    1: "❌",
    -1: "⭕"
}

for row in range(3):

    cols = st.columns(3)

    for col in range(3):

        with cols[col]:

            value = board[row, col]

            button_text = symbols[value]

            disabled = (
                value != 0 or
                st.session_state.winner is not None
            )

            if st.button(
                button_text,
                key=f"cell_{row}_{col}",
                disabled=disabled,
                use_container_width=True
            ):

                make_move(row, col)

                st.rerun()


# ---------------------------------
# GAME CONTROLS
# ---------------------------------

st.markdown("---")

b1, b2 = st.columns(2)

with b1:

    if st.button("🔄 New Game", use_container_width=True):

        new_game()
        st.rerun()

with b2:

    if st.button("🗑️ Reset Score", use_container_width=True):

        reset_score()
        st.rerun()


# ---------------------------------
# FOOTER
# ---------------------------------

st.markdown("""
<br>
<div style="text-align:center; color:#94A3B8;">

    Made with ❤️ using Python, NumPy & Streamlit

</div>
""", unsafe_allow_html=True)