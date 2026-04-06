# 📚 Classroom Audio Analysis MVP

## 🔍 Overview

This project presents a lightweight system to analyze classroom audio recordings and estimate interaction patterns between teachers and students. The system processes audio input, extracts speech-based insights, and computes engagement metrics to evaluate classroom dynamics.

---

## ⚙️ Approach

The system follows a multi-step pipeline:

### 1. Audio Input
- Users upload classroom audio in `.mp3` or `.wav` format.
- `.mp3` files are converted to `.wav` for compatibility.

### 2. Speech Recognition
- The audio is divided into smaller chunks (20–30 seconds).
- Each chunk is transcribed using Google Speech Recognition.
- Transcriptions are combined to form the final transcript.

### 3. Audio Analysis
- Audio energy (RMS) is computed using `librosa`.
- High-energy segments are assumed to represent **teacher speech**.
- Low-energy segments are considered **silence**.
- Remaining segments are approximated as **student speech**.

### 4. Text-Based Analysis
- Questions are identified using keyword-based rules and punctuation.
- Student responses are estimated based on short sentence detection.

### 5. Metric Calculation
- Engagement metrics are computed using speech time and interaction counts.

---

## 📊 Engagement Metrics

### 1. Teacher Dominance Ratio (TDR)

**Formula:**
TDR = Teacher Speaking Time / Total Speaking Time

**Description:**  
Indicates how much the teacher dominates the conversation.

---

### 2. Student Participation Indicator (SPI)

**Formula:**
SPI = Student Speaking Time / Total Speaking Time

**Description:**  
Measures the level of student involvement.

---

### 3. Interaction Count (IC)

**Formula:**
IC = Number of Questions + Student Responses

**Description:**  
Represents total classroom interaction.

---

### 4. Response Rate (RR)

**Formula:**
RR = Student Responses / Number of Questions

**Description:**  
Measures how actively students respond to teacher questions.

---

## 🛠 Tools and Technologies Used

- **Python** – Core programming language  
- **Streamlit** – For building the demo interface  
- **SpeechRecognition** – For converting speech to text  
- **Google Speech Recognition API** – For transcription  
- **Librosa** – For audio signal processing  
- **Pydub** – For audio format conversion (MP3 → WAV)  

---

## ⚠️ Assumptions

- Louder speech corresponds to the **teacher**  
- Lower-energy or less dominant speech is attributed to **students**  
- Short sentences (≤ 3 words) are considered **student responses**  
- Questions are detected using **keywords and punctuation**  
- Overlapping speech is not explicitly separated  

---

## 🚫 Limitations

- Speech recognition may not capture **low-volume student speech accurately**  
- Cannot distinguish between multiple speakers explicitly (no speaker diarization)  
- Background noise may affect energy-based classification  
- Question detection is **rule-based**, not context-aware  
- Accuracy depends on audio quality and clarity  

---

## 🚀 Future Improvements

- Integrate **speaker diarization** for accurate speaker separation  
- Use advanced models like **Whisper** for better transcription  
- Add **real-time analysis** with live audio input  
- Improve student response detection using NLP models  

---

## 🎯 Conclusion

This MVP provides a simple yet effective way to approximate classroom engagement using audio and speech analysis. While it uses heuristic-based methods, it offers meaningful insights into teaching dynamics and student participation.

---

## 📌 How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
