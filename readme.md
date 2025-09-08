# Python Lyric Finder 🎵

A command-line tool built with Python that allows you to instantly fetch the lyrics for almost any song. Simply provide the song title and artist, and the script will connect to the Genius API to display the lyrics directly in your terminal.

This project is a great example of how to interact with a public API to create a fun and useful application.

## Features
-   **Interactive CLI**: A user-friendly command-line interface.
-   **Powered by Genius**: Fetches high-quality, accurate lyrics from the extensive Genius.com database.
-   **Simple & Fast**: Get the lyrics you want in seconds without opening a browser.
-   **Cross-Platform**: Works on Windows, macOS, and Linux.

---

## 🛠️ Setup and Installation

Follow these steps carefully to get the lyric finder running on your machine. The most important part is getting your API key from Genius.

### Step 1: Clone the Repository
First, get the project files onto your local machine using Git.
```bash
git clone [https://github.com/your-username/Python-Lyric-Finder.git](https://github.com/your-username/Python-Lyric-Finder.git)
cd Python-Lyric-Finder
```

### Step 2: Set Up a Virtual Environment (Recommended)
Using a virtual environment keeps your project's dependencies isolated.

* **On Windows**:
    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

* **On macOS / Linux**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

### Step 3: Get Your Genius API Key
This script requires a personal "access token" to communicate with the Genius database.

1.  **Navigate to the Genius API page**: Go to **[https://genius.com/api-clients](https://genius.com/api-clients)** and log in or sign up for a Genius account.

2.  **Create a New API Client**: Click the **"New API Client"** button. You will see a form.
    

3.  **Fill Out the Form**:
    * **APP NAME**: Give your project a name. This is for your reference only.
        * *Example*: `My Python Lyric Finder`
    * **APP WEBSITE URL**: Genius now requires this field. You can use your GitHub profile URL as a placeholder.
        * *Example*: `https://github.com/your-username`
    * **ICON URL** & **REDIRECT URI**: You can **leave these fields blank**.
    * Click **"Save"**.

4.  **Generate and Copy Your Token**: You will be redirected to a page with your client details.
    * Find the text that says **"CLIENT ACCESS TOKEN"**. Next to it, click the blue **"Generate Access Token"** link.
    * A long string of characters will appear. **This is your API key!** Copy this token immediately and save it somewhere safe.

    > **Important**: You need the **Client Access Token**, not the "Client ID" or "Client Secret".

### Step 4: Install the Required Library
Now, install the `lyricsgenius` library, which is a helpful wrapper that makes using the Genius API easy.

* **Installation Command**:
    ```bash
    pip install lyricsgenius
    ```

---

## 🚀 How to Use

1.  **Add Your API Key to the Script**:
    * Open the `lyric_finder.py` file in your code editor.
    * Find the following line at the top of the script:
        ```python
        genius_api_token = "PASTE_CLIENT_ACCESS_TOKEN_ANDA_DI_SINI"
        ```
    * Replace `"PASTE_CLIENT_ACCESS_TOKEN_ANDA_DI_SINI"` with the **Client Access Token** you just copied from Genius.

    > **⚠️ SECURITY WARNING**: Never share this key or upload it to a public GitHub repository. If your key is exposed, others can use it with your account.

2.  **Run the Script**:
    * Open your terminal, make sure you are in the project directory, and your virtual environment is active.
    * Run the script with the following command:
        ```bash
        python lyric_finder.py
        ```

3.  **Follow the Prompts**:
    * The script will first ask for the song title.
    * Then, it will ask for the artist's name. Providing both gives the most accurate results.

---

## 🎯 Expected Result

When you run the script, your terminal will look like this. After a brief search, the lyrics will be printed directly to the console.

**Terminal Interaction Example:**
```
🎤 Selamat Datang di Pencari Lirik!
---------------------------------
Masukkan judul lagu: Bohemian Rhapsody
Masukkan nama artis: Queen

🔎 Mencari lirik untuk 'Bohemian Rhapsody' oleh Queen...

==================================================
🎵 Lirik: Bohemian Rhapsody - Queen
==================================================

Is this the real life? Is this just fantasy?
Caught in a landslide, no escape from reality
Open your eyes, look up to the skies and see
I'm just a poor boy, I need no sympathy
Because I'm easy come, easy go, little high, little low
Any way the wind blows doesn't really matter to me, to me
...
(The rest of the lyrics will appear here)
```