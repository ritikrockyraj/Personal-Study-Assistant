import os
import json
import streamlit as st
from src.assistant import StudyAssistant

st.set_page_config(
    page_title="Personal Study Assistant",
    page_icon="",
    layout="wide"
)

st.title("Personal Study Assistant")
st.markdown("Upload your study materials and let AI help you learn effectively.")

if "assistant" not in st.session_state:
    st.session_state.assistant = StudyAssistant()
if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = None
if "quiz_answers" not in st.session_state:
    st.session_state.quiz_answers = []
if "flashcards" not in st.session_state:
    st.session_state.flashcards = None
if "current_card" not in st.session_state:
    st.session_state.current_card = 0
if "show_answer" not in st.session_state:
    st.session_state.show_answer = False

with st.sidebar:
    st.header("Upload Material")
    uploaded_file = st.file_uploader("Choose a PDF or TXT file", type=["pdf", "txt"])

    if uploaded_file:
        file_path = os.path.join("data", uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        if st.button("Load Document"):
            with st.spinner("Processing document..."):
                try:
                    result = st.session_state.assistant.load_document(file_path)
                    st.success(result)
                except ValueError as e:
                    st.error(str(e))

    st.divider()
    st.header("Actions")
    action = st.radio(
        "Choose an action:",
        ["Summarize", "Generate Quiz", "Create Flashcards", "Ask Questions"]
    )

main_col, info_col = st.columns([3, 1])

with info_col:
    st.subheader("Document Info")
    try:
        info = st.session_state.assistant.get_document_info()
        st.write(f"**Pages:** {info['num_pages']}")
        st.write(f"**Chunks:** {info['num_chunks']}")
        st.write(f"**Characters:** {info['total_characters']:,}")
    except Exception:
        st.info("No document loaded yet.")

with main_col:
    if action == "Summarize":
        st.subheader("Document Summary")
        if st.button("Generate Summary", type="primary"):
            with st.spinner("Generating summary..."):
                try:
                    summary = st.session_state.assistant.summarize()
                    st.markdown(summary)
                    output_path = os.path.join("outputs", "summary.txt")
                    with open(output_path, "w") as f:
                        f.write(summary)
                    st.caption(f"Summary saved to {output_path}")
                except ValueError as e:
                    st.error(str(e))

    elif action == "Generate Quiz":
        st.subheader("Quiz Generator")
        num_questions = st.slider("Number of questions", 3, 15, 5)

        if st.button("Generate Quiz", type="primary"):
            with st.spinner("Generating quiz..."):
                try:
                    st.session_state.quiz_data = st.session_state.assistant.generate_quiz(num_questions)
                    st.session_state.quiz_answers = [""] * num_questions
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        if st.session_state.quiz_data:
            st.divider()
            for i, q in enumerate(st.session_state.quiz_data):
                st.markdown(f"**Question {i + 1}:** {q['question']}")
                options_list = [f"{k}: {v}" for k, v in q["options"].items()]
                st.session_state.quiz_answers[i] = st.radio(
                    "Select your answer:",
                    options_list,
                    key=f"q_{i}"
                )

            if st.button("Submit Quiz", type="primary"):
                parsed_answers = [ans.split(":")[0] for ans in st.session_state.quiz_answers]
                results = st.session_state.assistant.grade_quiz(
                    st.session_state.quiz_data,
                    parsed_answers
                )
                st.success(f"Score: {results['score']:.1f}% ({results['correct']}/{results['total']})")
                for r in results["results"]:
                    icon = "" if r["is_correct"] else ""
                    st.markdown(f"{icon} Q{r['question_number']}: You answered **{r['user_answer']}** | Correct: **{r['correct_answer']}**")
                    st.caption(r["explanation"])

    elif action == "Create Flashcards":
        st.subheader("Flashcard Creator")
        num_cards = st.slider("Number of flashcards", 5, 20, 10)

        if st.button("Generate Flashcards", type="primary"):
            with st.spinner("Creating flashcards..."):
                try:
                    st.session_state.flashcards = st.session_state.assistant.create_flashcards(num_cards)
                    st.session_state.current_card = 0
                    st.session_state.show_answer = False
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))

        if st.session_state.flashcards:
            st.divider()
            total = len(st.session_state.flashcards)
            card = st.session_state.flashcards[st.session_state.current_card]

            st.caption(f"Card {st.session_state.current_card + 1} of {total}")
            st.progress((st.session_state.current_card + 1) / total)

            st.markdown(f"**Front:** {card['front']}")

            if st.button("Show Answer"):
                st.session_state.show_answer = True

            if st.session_state.show_answer:
                st.markdown(f"**Back:** {card['back']}")
                st.caption(f"Category: {card.get('category', 'General')}")

            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("Previous") and st.session_state.current_card > 0:
                    st.session_state.current_card -= 1
                    st.session_state.show_answer = False
                    st.rerun()
            with col2:
                if st.button("Flip"):
                    st.session_state.show_answer = not st.session_state.show_answer
                    st.rerun()
            with col3:
                if st.button("Next") and st.session_state.current_card < total - 1:
                    st.session_state.current_card += 1
                    st.session_state.show_answer = False
                    st.rerun()

            if st.button("Export Flashcards"):
                export_text = st.session_state.flashcards
                output_path = os.path.join("outputs", "flashcards.json")
                with open(output_path, "w") as f:
                    json.dump(export_text, f, indent=2)
                st.caption(f"Flashcards saved to {output_path}")

    elif action == "Ask Questions":
        st.subheader("Ask Questions About Your Material")
        question = st.text_input("Enter your question:")

        if st.button("Ask", type="primary") and question:
            with st.spinner("Finding answer..."):
                try:
                    result = st.session_state.assistant.ask(question)
                    st.markdown(f"**Answer:** {result['answer']}")
                    if result["source_documents"]:
                        with st.expander("View Sources"):
                            for i, doc in enumerate(result["source_documents"]):
                                page = doc.metadata.get("page", "?")
                                st.markdown(f"**Source {i + 1} · page {page}:**")
                                st.text(doc.page_content)
                except ValueError as e:
                    st.error(str(e))
