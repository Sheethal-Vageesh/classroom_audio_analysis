import streamlit as st
import os
from pydub import AudioSegment

# 👉 Import your existing functions
from audio_analysis import (
    recognize_audio_chunks,
    # recognize_audio_whisper,
    count_questions,
    analyze_audio,
    estimate_student_responses,
    calculate_engagement_metrics
)

# -------------------------------
# 🔄 Convert MP3 → WAV
# -------------------------------
def convert_to_wav(input_file, output_file="temp.wav"):
    audio = AudioSegment.from_file(input_file)
    audio.export(output_file, format="wav")
    return output_file


st.set_page_config(page_title="Classroom Analysis", layout="wide")

st.title("📚 Classroom Audio Analysis MVP")

# -------------------------------
# 📂 Upload Audio (MP3/WAV)
# -------------------------------
uploaded_file = st.file_uploader(
    "Upload Classroom Audio",
    type=["mp3", "wav"]
)

if uploaded_file is not None:

    # Save uploaded file
    input_path = uploaded_file.name
    with open(input_path, "wb") as f:
        f.write(uploaded_file.read())

    st.audio(input_path)

    if st.button("🔍 Analyze Classroom"):

        with st.spinner("Processing audio..."):

            # ✅ Convert to WAV if needed
            if input_path.endswith(".mp3"):
                wav_file = convert_to_wav(input_path)
            else:
                wav_file = input_path

            # 🔤 Transcript
            text = recognize_audio_chunks(wav_file)
            # text = recognize_audio_whisper(wav_file)

            # ❓ Questions & Responses
            questions = count_questions(text)
            responses = estimate_student_responses(text)

            # 🔊 Audio Analysis
            total, teacher, student, silence = analyze_audio(wav_file)

            # 📊 Metrics
            metrics = calculate_engagement_metrics(
                teacher,
                student,
                total,
                questions,
                responses
            )

        # -------------------------------
        # 📝 Transcript
        # -------------------------------
        st.subheader("📝 Transcript")
        st.write(text if text else "No speech detected")

        # -------------------------------
        # 📊 Metrics
        # -------------------------------
        st.subheader("📊 Engagement Metrics")
        st.json(metrics)

        # -------------------------------
        # ⏱ Time Analysis
        # -------------------------------
        st.subheader("⏱ Time Analysis")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Time", f"{round(total,2)} sec")
        col2.metric("Teacher Time", f"{round(teacher,2)} sec")
        col3.metric("Student Time", f"{round(student,2)} sec")
        col4.metric("Silence", f"{round(silence,2)} sec")

        # -------------------------------
        # 💬 Interaction
        # -------------------------------
        st.subheader("💬 Interaction Details")
        st.write(f"Questions Asked: {questions}")
        st.write(f"Estimated Student Responses: {responses}")

        # -------------------------------
        # 🧠 Summary
        # -------------------------------
        st.subheader("🧠 Classroom Summary")

        if metrics["Teacher Dominance Ratio"] > 0.7:
            summary = "Teacher is highly dominant. "
        elif metrics["Teacher Dominance Ratio"] > 0.5:
            summary = "Balanced interaction. "
        else:
            summary = "High student engagement. "

        if metrics["Response Rate"] < 0.5:
            summary += "Students are less responsive."
        else:
            summary += "Students are actively participating."

        st.success(summary)