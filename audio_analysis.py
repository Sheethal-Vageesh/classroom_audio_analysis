import speech_recognition as sr
import os
import librosa
from pydub import AudioSegment


def recognize_audio_chunks(audio_file):
    recognizer = sr.Recognizer()

    if not os.path.exists(audio_file):
        return f"Error: File '{audio_file}' not found."

    full_text = ""

    try:
        with sr.AudioFile(audio_file) as source:
            duration = source.DURATION
            print("Audio Duration:", source.DURATION)
            chunk_duration = 30  # seconds

            for i in range(0, int(duration), chunk_duration):
                print(f"Processing chunk {i} to {i+chunk_duration} seconds...")

                source = sr.AudioFile(audio_file)
                with source as s:
                    audio_data = recognizer.record(s, offset=i, duration=chunk_duration)

                try:
                    text = recognizer.recognize_google(audio_data, language='hi-IN')
                    full_text += text + " "
                except sr.UnknownValueError:
                    print(f"Could not understand chunk {i}")
                except sr.RequestError as e:
                    print(f"API error: {e}")

        return full_text

    except Exception as e:
        return f"Error: {str(e)}"


def count_questions(text):
    question_words = [
        "क्या", "क्यों", "कैसे", "कब", "कौन", "कहाँ",
        "what", "why", "how", "when", "who"
    ]

    count = 0

    sentences = text.split()

    for word in sentences:
        if word.endswith("?") or word.lower() in question_words:
            count += 1

    return count



def analyze_audio(audio_file):
    y, sr = librosa.load(audio_file)

    frame_length = 2048
    hop_length = 512

    energy = librosa.feature.rms(y=y, frame_length=frame_length, hop_length=hop_length)[0]

    threshold = 0.02  # adjust if needed

    teacher_frames = energy > threshold
    silence_frames = energy < 0.005

    total_time = len(y) / sr
    teacher_time = sum(teacher_frames) * hop_length / sr
    silence_time = sum(silence_frames) * hop_length / sr

    student_time = total_time - teacher_time - silence_time

    return total_time, teacher_time, student_time, silence_time


def estimate_student_responses(text):
    sentences = text.split(".")
    short_responses = 0

    for s in sentences:
        if len(s.split()) <= 3:  # short reply
            short_responses += 1

    return short_responses



def calculate_engagement_metrics(teacher_time, student_time, total_time, num_questions, num_responses):
    
    metrics = {}

    # ✅ 1. Teacher Dominance Ratio (TDR)
    if total_time > 0:
        tdr = teacher_time / total_time
    else:
        tdr = 0

    metrics["Teacher Dominance Ratio"] = round(tdr, 2)

    # ✅ 2. Student Participation Indicator (SPI)
    if total_time > 0:
        spi = student_time / total_time
    else:
        spi = 0

    metrics["Student Participation Indicator"] = round(spi, 2)

    # ✅ 3. Interaction Count (IC)
    ic = num_questions + num_responses
    metrics["Interaction Count"] = ic

    # ✅ 4. Response Rate (Bonus)
    if num_questions > 0:
        rr = num_responses / num_questions
    else:
        rr = 0

    metrics["Response Rate"] = round(rr, 2)

    return metrics



def convert_to_wav(input_file, output_file="temp.wav"):
    audio = AudioSegment.from_file(input_file)
    audio.export(output_file, format="wav")
    return output_file

if __name__ == "__main__":
    audio_file = "temp_sample1_chunk2.wav"

    text = recognize_audio_chunks(audio_file)
    # text = recognize_audio_whisper(audio_file)
    print("\nFinal Transcription:\n", text)

    questions = count_questions(text)
    responses = estimate_student_responses(text)

    total, teacher, student, silence = analyze_audio(audio_file)

    print("\n===== Classroom Analysis =====")
    print(f"Total Duration: {total:.2f} sec")
    print(f"Teacher Speaking Time: {teacher:.2f} sec")
    print(f"Student Speaking Time (approx): {student:.2f} sec")
    print(f"Silence Duration: {silence:.2f} sec")

    print(f"\nNumber of Questions Asked: {questions}")
    print(f"Estimated Student Responses: {responses}")

    metrics = calculate_engagement_metrics(
        teacher,
        student,
        total,
        questions,
        responses
    )

    # Step 5: Print Results
    print("\n===== Engagement Metrics =====")
    for key, value in metrics.items():
        print(f"{key}: {value}")











# import whisper


# def recognize_audio_whisper(audio_file):
#     model = whisper.load_model("base")  # options: tiny, base, small, medium

#     print("Transcribing using Whisper...")

#     result = model.transcribe(
#         audio_file,
#         task="transcribe",   # ✅ keep original language
#         language="hi",        # ✅ force Hindi
#         verbose=True
#     )

#     return result["text"]
