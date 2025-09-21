# Aiogram Bot Template

A starter template for building Telegram bots using **Aiogram**.

---

## 🚀 Overview

This repository provides a ready-to-use structure for quickly creating and scaling Telegram bots with the **Aiogram** framework.  
It includes handlers, keyboards, states (FSM), middlewares, filters, and utilities to help you start coding right away.


---

## 📂 Project Structure
```bash
aiogram-bot-template/
├── app.py # Entry point of the bot
├── loader.py # Configuration, bot and dispatcher initialization
├── requirements.txt # Project dependencies
├── .env.dist # Example environment file
│
├── data/ # Static data, config templates, and text files
├── filters/ # Custom filters for message/command processing
│
├── handlers/ # Message & event handlers
│ ├── channels/ # Handlers for channel-related updates
│ ├── errors/ # Error handlers and exceptions processing
│ └── users/ # Handlers for user messages and commands
│
├── keyboards/ # Inline and reply keyboard definitions
├── middlewares/ # Middlewares for processing updates before handlers
├── states/ # FSM (Finite State Machine) states for dialogs
├── utils/ # Helper functions, services, and additional tools
```

---

## 🔧 Installation & Setup

1. Clone the repository:  
   ```bash
   git clone https://github.com/robiya07/aiogram-bot-template.git
   ```
2. Navigate into the project:
   ```bash
   cd aiogram-bot-template
   ```
3. Create and activate a virtual environment:
   ```bash
    python3 -m venv venv
    source venv/bin/activate   # Linux/macOS
    venv\Scripts\activate      # Windows
   ```
4. Install dependencies:
   ```bash
     pip install -r requirements.txt
   ```
5. Copy .env.dist -> .env and update environment variables:
   ```bash
     BOT_TOKEN=your_bot_token_here (Add other settings like DB credentials, API keys, etc.)
   ```
6. Run the bot:
   ```bash
     python app.py
   ```

---

📜 License

This project is licensed under the MIT License. Feel free to use and modify it for your own projects.
