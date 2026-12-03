import random
import re
from urllib.parse import quote_plus

import streamlit as st
from pypdf import PdfReader

st.set_page_config(page_title="Study Buddy", page_icon="📚", layout="centered")

st.markdown(
    """
    <style>
      .block-container { max-width: 900px; padding-top: 2rem; }
      div[data-testid="stMetric"] { background: #f5f2ff; padding: 1rem; border-radius: 12px; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("📚 Study Buddy")
st.write("Your friendly study space. Start with your own notes, or choose a web search.")

mode = st.radio(
    "Where should we look?",
    ["Use my sources", "Search the web"],
    horizontal=True,
    help="Your notes stay in this app. Web searches open Google in a new tab.",
)

notes = ""
if mode == "Use my sources":
    st.subheader("Add your study material")
    notes = st.text_area(
        "Paste notes here",
        height=160,
        placeholder="Paste class notes or a textbook excerpt...",
    )
    uploaded = st.file_uploader("Or add a .txt or PDF file", type=["txt", "pdf"])
    if uploaded is not None:
        try:
            if uploaded.name.lower().endswith(".pdf"):
                pdf = PdfReader(uploaded)
                uploaded_text = "\n".join(page.extract_text() or "" for page in pdf.pages)
            else:
                uploaded_text = uploaded.getvalue().decode("utf-8", errors="replace")
            notes = "\n".join(part for part in [notes, uploaded_text] if part.strip())
            st.success(f"Loaded {uploaded.name}")
        except Exception as error:
            st.error(f"I couldn't read that file: {error}")
    st.caption("This first version works in your browser session and does not send notes to an AI service.")
else:
    st.info("Web mode searches Google. Your study notes are not used in web mode.")


def get_sentences(text):
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+|\n+", text) if len(part.strip()) >= 20]


def make_cards(text):
    cards = []
    for sentence in get_sentences(text):
        words = re.findall(r"\b[A-Za-z][A-Za-z'-]{5,}\b", sentence)
        if not words:
            continue
        answer = max(words, key=len).strip("-' ")
        question = re.sub(rf"\b{re.escape(answer)}\b", "______", sentence, count=1, flags=re.IGNORECASE)
        cards.append({"question": question, "answer": answer})
    return cards


tab_ask, tab_cards, tab_quiz, tab_video = st.tabs(
    ["💬 Ask", "🃏 Flashcards", "✨ Quiz", "▶ Find a video"]
)

with tab_ask:
    st.subheader("Ask a study question")
    with st.form("ask_form"):
        question = st.text_input("Your question", placeholder="What would you like to understand?")
        ask_clicked = st.form_submit_button("Ask")
    if ask_clicked and question.strip():
        if mode == "Search the web":
            url = "https://www.google.com/search?q=" + quote_plus(question)
            st.link_button("Open Google results ↗", url)
            st.caption("These results come from Google, not your notes.")
        elif not notes.strip():
            st.warning("Add some notes above first, or switch to Search the web.")
        else:
            terms = set(re.findall(r"[a-z0-9]{3,}", question.lower()))
            ranked = sorted(
                ((sum(term in sentence.lower() for term in terms), sentence) for sentence in get_sentences(notes)),
                reverse=True,
            )
            matches = [sentence for score, sentence in ranked[:3] if score > 0]
            if matches:
                st.markdown("**I found this in your notes:**")
                for sentence in matches:
                    st.write("• " + sentence)
                st.caption("This starter searches for matching sentences; it is not an AI-generated explanation yet.")
            else:
                st.warning("I couldn't find that in your notes. Switch to Search the web if you'd like to look online.")

with tab_cards:
    st.subheader("Make studying stick")
    if mode != "Use my sources":
        st.info("Switch to Use my sources and add notes to make flashcards.")
    elif not notes.strip():
        st.info("Add some notes above, then your flashcards will appear here.")
    else:
        cards = make_cards(notes)
        if not cards:
            st.warning("Add a few complete sentences with longer key words to make flashcards.")
        else:
            if "card_index" not in st.session_state:
                st.session_state.card_index = 0
            st.session_state.card_index %= len(cards)
            card = cards[st.session_state.card_index]
            st.markdown(f"### Fill in the missing word\n\n> {card['question']}")
            if st.button("Show answer", key="show_card_answer"):
                st.success(card["answer"])
            col_prev, col_count, col_next = st.columns([1, 2, 1])
            if col_prev.button("← Previous", key="previous_card"):
                st.session_state.card_index = (st.session_state.card_index - 1) % len(cards)
                st.rerun()
            col_count.markdown(f"<p style='text-align:center'>Card {st.session_state.card_index + 1} of {len(cards)}</p>", unsafe_allow_html=True)
            if col_next.button("Next →", key="next_card"):
                st.session_state.card_index = (st.session_state.card_index + 1) % len(cards)
                st.rerun()

with tab_quiz:
    st.subheader("Try a mini quiz")
    if mode != "Use my sources":
        st.info("Switch to Use my sources and add notes to make a quiz.")
    elif not notes.strip():
        st.info("Add some notes above, then your quiz will appear here.")
    else:
        cards = make_cards(notes)
        if len(cards) < 2:
            st.warning("Add at least two full sentences with longer key words to make a quiz.")
        else:
            if st.button("Make a new quiz", key="new_quiz") or "quiz_cards" not in st.session_state:
                st.session_state.quiz_cards = random.sample(cards, min(5, len(cards)))
                st.session_state.pop("quiz_score", None)
            quiz_cards = st.session_state.quiz_cards
            with st.form("quiz_form"):
                answers = []
                for index, card in enumerate(quiz_cards):
                    st.markdown(f"**{index + 1}. Fill in the blank:** {card['question']}")
                    distractors = [item["answer"] for item in cards if item["answer"].lower() != card["answer"].lower()]
                    choices = [card["answer"]] + random.sample(distractors, min(2, len(distractors)))
                    random.shuffle(choices)
                    answers.append(st.radio("Choose an answer", choices, key=f"quiz_{index}", label_visibility="collapsed"))
                submitted = st.form_submit_button("Check my answers")
            if submitted:
                score = sum(answer.lower() == card["answer"].lower() for answer, card in zip(answers, quiz_cards))
                st.success(f"You got {score} out of {len(quiz_cards)}! Keep going ✨")
                for index, (answer, card) in enumerate(zip(answers, quiz_cards), start=1):
                    if answer.lower() != card["answer"].lower():
                        st.write(f"{index}. The answer was **{card['answer']}**")

with tab_video:
    st.subheader("See a topic explained")
    with st.form("video_form"):
        topic = st.text_input("What topic should the video explain?", placeholder="For example: photosynthesis")
        video_clicked = st.form_submit_button("Find videos")
    if video_clicked and topic.strip():
        url = "https://www.youtube.com/results?search_query=" + quote_plus(topic + " explained for students")
        st.link_button("Open YouTube results ↗", url)
        st.caption("Choose a video that fits your class and check that its information is reliable.")

st.divider()
st.caption("A beginner project: Ask matches sentences in your notes. Flashcards and quizzes are simple practice tools, not an AI tutor yet.")
