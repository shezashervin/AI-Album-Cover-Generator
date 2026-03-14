 AI-Powered Album Cover Generator 🎵

Generate a complete album concept — **name, tagline, and cover art — from a single prompt.**

This project explores how **Generative AI** can automate the creative branding process for music. By describing the **mood or genre of an album**, the application generates album name ideas with taglines and produces a custom album cover using AI.

The workflow runs inside an interactive **Streamlit application**, allowing users to quickly experiment with different prompts and instantly generate album concepts.

---

 ✨ Features

 Generate **album names** from a single prompt
 Automatically create **matching taglines**
 Generate **custom AI album cover art**
 Interactive **Streamlit interface**
 Maintains generated ideas using **session state**

---

 🧠 How It Works

1. The user enters a short description of an album (genre, mood, theme).
2. The prompt is processed using **GPT-4o Mini** through the OpenAI API.
3. The model generates multiple **album name and tagline ideas**.
4. After selecting a concept, the prompt is sent to the **GPT Image model**.
5. The model generates a **custom album cover image**.
6. Results are displayed inside the Streamlit interface.

---

 🛠 Tech Stack

  Python
  Streamlit
  OpenAI API
  GPT-4o Mini
  GPT Image Model
  Python Dotenv

---

 🧩 Core Concepts

  Prompt engineering
  Generative AI (text + image generation)
  API integration
  Session state management

---

 💡 Example Prompt

```
 A nostalgic lo-fi hip hop album inspired by rainy nights in Tokyo. 
```

The application generates **album names, taglines, and a custom AI album cover** based on the prompt.

---

 📌 Project Purpose

This project demonstrates how AI models for text and image generation can be combined to quickly build creative tools that automate parts of the design and branding workflow.
