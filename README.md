# 🇧🇩 Bengali Text-to-Speech (TTS)

This project is a simple Python script that converts Bengali text into highly realistic, premium neural audio (MP3) using Microsoft Edge TTS (Azure Neural Voices). It is completely free and requires no API keys.

## ✨ Features
*   **High-Quality Neural Voices**: Uses Microsoft Azure's TTS engine for natural-sounding Bengali pronunciation.
*   **100% Free**: No API keys, no subscriptions, no Google Cloud setup required.
*   **Multiple Voices**: Supports both Bangladeshi and Indian Bengali accents (Male and Female).
*   **Auto Playback**: Automatically plays the generated audio file upon completion (on Windows).

## 🚀 Setup & Installation

1.  **Clone the repository** (if applicable) or download the files.
2.  **Create a Virtual Environment** (Recommended):
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 💻 Usage

1. Open `main.py` and modify the `text` variable with your desired Bengali sentence.
2. You can also change the `voice` variable. Available voices:
    *   `bn-IN-TanishaaNeural` (Indian Female) - **Default & Highly Stable**
    *   `bn-IN-BashkarNeural` (Indian Male)
    *   `bn-BD-NabanitaNeural` (Bangladeshi Female) *(Note: Occasionally faces API issues)*
    *   `bn-BD-PradeepNeural` (Bangladeshi Male)
3. **Run the script**:
    ```bash
    python main.py
    ```
4. The audio will be saved as `output.mp3` in the same directory and will play automatically.

## ⚠️ Troubleshooting
If you encounter a `NoAudioReceived` error when running the script, it means the selected voice might be temporarily unavailable or having network issues. Try changing the `voice` variable to another one like `bn-IN-TanishaaNeural`.
