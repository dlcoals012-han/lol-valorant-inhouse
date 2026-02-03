import streamlit as st
import random

st.set_page_config(page_title="내전 매니저", layout="wide")

st.title("🎮 LoL / VALORANT 내전 매니저")

# ---------------- 설정 ----------------
game = st.selectbox("게임 선택", ["LoL", "VALORANT"])
mode = st.radio("내전 방식", ["10인 추천 배정", "20인 경매"])

st.divider()

# ---------------- 플레이어 입력 ----------------
max_players = 10 if mode == "10인 추천 배정" else 20
players = []

st.subheader("플레이어 목록")
cols = st.columns(5)
for i in range(max_players):
    with cols[i % 5]:
        name = st.text_input(f"플레이어 {i+1}", key=f"p{i}")
        if name:
            players.append(name)

# ---------------- 10인 추천 배정 ----------------
if mode == "10인 추천 배정" and len(players) == 10:
    st.subheader("🔀 추천 팀 배정")

    if "teamA" not in st.session_state:
        shuffled = players[:]
        random.shuffle(shuffled)
        st.session_state.teamA = shuffled[:5]
        st.session_state.teamB = shuffled[5:]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 팀 A")
        st.session_state.teamA = st.multiselect(
            "팀 A (원하면 수정 가능)",
            players,
            default=st.session_state.teamA,
        )

    with col2:
        st.markdown("### 팀 B")
        st.session_state.teamB = st.multiselect(
            "팀 B (원하면 수정 가능)",
            players,
            default=st.session_state.teamB,
        )

    if st.button("다시 추천"):
        shuffled = players[:]
        random.shuffle(shuffled)
        st.session_state.teamA = shuffled[:5]
        st.session_state.teamB = shuffled[5:]
        st.rerun()

# ---------------- 20인 경매 ----------------
if mode == "20인 경매" and len(players) >= 2:
    st.subheader("💰 경매 내전")

    if "gold" not in st.session_state:
        st.session_state.gold = {"A": 100, "B": 100}
        st.session_state.teams = {"A": [], "B": []}
        st.session_state.pool = players[:]

    colA, colB = st.columns(2)
    colA.metric("팀 A 골드", st.session_state.gold["A"])
    colB.metric("팀 B 골드", st.session_state.gold["B"])

    st.divider()

    for p in st.session_state.pool[:]:
        st.markdown(f"### {p}")
        bidA = st.number_input(
            f"A팀 입찰가 - {p}",
            0,
            st.session_state.gold["A"],
            0,
            key=f"A_{p}",
        )
        bidB = st.number_input(
            f"B팀 입찰가 - {p}",
            0,
            st.session_state.gold["B"],
            0,
            key=f"B_{p}",
        )

        if st.button(f"낙찰 ({p})", key=f"win_{p}"):
            if bidA > bidB and bidA > 0:
                st.session_state.gold["A"] -= bidA
                st.session_state.teams["A"].append(p)
            elif bidB > bidA and bidB > 0:
                st.session_state.gold["B"] -= bidB
                st.session_state.teams["B"].append(p)
            else:
                st.warning("입찰가가 같거나 0입니다")
                st.stop()

            st.session_state.pool.remove(p)
            st.rerun()

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("## 팀 A")
        st.write(st.session_state.teams["A"])
    with col2:
        st.markdown("## 팀 B")
        st.write(st.session_state.teams["B"])
