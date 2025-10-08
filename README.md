# 🎓 AI-Powered Study Buddy

[cite_start]An interactive web application built with **Streamlit** that leverages the **Gemini API** to help students with common study tasks, including explaining topics, summarizing notes, and generating quizzes or flashcards instantly[cite: 1].

---

## ✨ Features

* [cite_start]**Explain Topic:** Get simple, clear explanations for any subject matter[cite: 1].
* [cite_start]**Summarize Notes:** Condense long study notes into concise summaries[cite: 1].
* [cite_start]**Generate Quiz:** Instantly create quiz questions with answers from your input (default is 5 questions)[cite: 1].
* [cite_start]**Create Flashcards:** Produce Q&A-style flashcards for effective memorization[cite: 1].
* [cite_start]**Gemini API Integration:** Powered by the `gemini-2.5-flash` model[cite: 3].

---

## 🚀 Setup and Installation

Follow these steps to get the AI Study Buddy running on your local machine.

### Prerequisites

* **Python 3.8+**
* A **Gemini API Key** (You can get one from [Google AI Studio](https://ai.google.dev/)).

### Step 1: Install Dependencies

[cite_start]You will need to install the packages listed in your `requirements.txt`[cite: 2].

1.  [cite_start]**Activate your virtual environment** (`venv`)[cite: 2].
    * **macOS/Linux:** `source venv/bin/activate`
    * **Windows:** `.\venv\Scripts\activate`

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Step 2: Configure the API Key

[cite_start]The application uses the `python-dotenv` library to securely load your API key from a **`.env`** file[cite: 2, 3].

1.  [cite_start]Create or verify the existence of a file named **`.env`** in the root directory of the project[cite: 3].
2.  Add your Gemini API key in the following format:

    ```text
    GEMINI_API_KEY="YOUR_API_KEY_HERE"
    ```
    [cite_start]*(**Note**: The `.gitignore` file is configured to ignore the `.env` file, ensuring your private key is not committed to version control[cite: 2].)*

---

## 💻 How to Run

1.  **Ensure your virtual environment is activated.**
2.  **Run the Streamlit application** from your terminal:

    ```bash
    streamlit run app.py
    ```

3.  The application will automatically open in your web browser, typically at `http://localhost:8501`.

---

## 📝 Usage Guide

1.  [cite_start]**Select a Task:** Use the sidebar radio buttons to choose the study task (e.g., "Explain Topic," "Generate Quiz")[cite: 1].
2.  [cite_start]**Enter Input:** Type the topic, notes, or concept into the main text area[cite: 1].
3.  [cite_start]**Generate:** Click the **"Generate"** button to receive the AI-powered result instantly[cite: 1].

---

## 📁 Project Files

| File Name | Purpose |
| :--- | :--- |
| `app.py` | The **Streamlit frontend**. [cite_start]Handles the UI, mode selection, user input, and result display[cite: 1]. |
| `backend.py` | The **Gemini API backend logic**. [cite_start]Configures the model and constructs the AI prompt based on the selected mode[cite: 3]. |
| `.env` | [cite_start]Stores the `GEMINI_API_KEY` securely as an environment variable[cite: 3]. |
| `requirements.txt` | [cite_start]Lists all necessary Python dependencies (streamlit, google-generativeai, python-dotenv)[cite: 2]. |
| `.gitignore` | Ensures development files like `venv/` and `.env` are not tracked by Git. |