# 💧 AquaTrack – Water Reminder & Hydration Tracker

A Python-powered **Water Reminder & Hydration Tracker** built with Streamlit. AquaTrack helps users maintain their daily hydration goals through customizable reminders, real-time progress tracking, and an interactive dashboard.

## 🌐 Live Demo

🚀 **Try AquaTrack Online:** (https://aquatrack-water-reminder.streamlit.app/)[https://aquatrack-water-reminder.streamlit.app/]

## 📸 Application Preview

<!-- Upload your application screenshot to a screenshots folder and update this path. -->

![AquaTrack Dashboard](screenshots/aquatrack-dashboard.png)

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Dashboard](#-dashboard)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [How to Run](#-how-to-run)
- [How It Works](#-how-it-works)
- [Future Improvements](#-future-improvements)
- [License](#-license)
- [Author](#-author)

## 📌 Overview

AquaTrack is designed to help users build consistent hydration habits by tracking daily water consumption and providing customizable drinking reminders.

The application provides an interactive Streamlit dashboard with two main sections:

- **Home Dashboard:** Displays the reminder timer, daily hydration progress, completed glasses, remaining glasses, and quick actions.
- **Settings:** Allows users to customize reminder intervals and daily hydration goals.

The project separates its user interface and business logic into two Python modules:

- `app.py` – Streamlit application and dashboard UI.
- `logic.py` – Water tracking, reminder management, and notification logic.

## ✨ Features

- 💧 **Daily Water Tracking:** Track the number of glasses consumed throughout the day.
- ⏰ **Customizable Reminders:** Set reminder intervals according to your preference.
- 🎯 **Daily Hydration Goal:** Set and update your daily water consumption target.
- 📊 **Progress Visualization:** View daily hydration progress through a dynamic circular progress indicator.
- ⏱️ **Live Countdown Timer:** Monitor the time remaining until the next reminder.
- ▶️ **Reminder Controls:** Start, pause, resume, and stop the reminder timer.
- 🔔 **Desktop Notifications:** Uses Python's Plyer notification library for supported local desktop environments.
- 📈 **Hydration Statistics:** View completed glasses, progress percentage, and remaining glasses.
- 🌗 **Light and Dark Themes:** Switch between dark and light dashboard themes.
- 📱 **Responsive Interface:** Custom CSS layout designed for desktop and mobile screens.
- 🔄 **Daily Reset:** Automatically starts a fresh daily tracking record when the date changes.
- ⚙️ **Settings Management:** Configure reminder intervals and daily hydration goals.

## 🖥️ Dashboard

### Home Dashboard

The home dashboard includes:

- Personalized greeting.
- Reminder countdown timer.
- Start, pause, resume, and stop controls.
- Daily hydration progress.
- Completed and remaining glasses.
- Quick Drink a Glass action.
- Reset Today action.

### Settings

Users can configure:

- Reminder interval in minutes.
- Daily water consumption goal in glasses.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Core application logic |
| Streamlit | Interactive web application |
| HTML5 | Dashboard structure and custom elements |
| CSS3 | Responsive styling and themes |
| Plyer | Local desktop notifications |
| JSON | Local hydration data storage |
| Threading | Background reminder management |
| Datetime | Date and time handling |

## 📂 Project Structure

```text
aquatrack-water-reminder/
│
├── app.py                 # Streamlit application and dashboard
├── logic.py               # Water tracking and reminder logic
├── requirements.txt       # Python dependencies
├── .gitignore             # Files excluded from Git
├── README.md              # Project documentation
└── LICENSE                # MIT License
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git installed on your system.
- VS Code or another Python-compatible editor.

### 1. Clone the Repository

```bash
git clone https://github.com/rrrsahil/aquatrack-water-reminder.git
```

### 2. Navigate to the Project Directory

```bash
cd aquatrack-water-reminder
```

### 3. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## ⚙️ How It Works

1. The application initializes the reminder manager and water tracker.
2. Users configure their reminder interval and daily hydration goal.
3. Users start the reminder timer from the dashboard.
4. The countdown tracks the time until the next reminder.
5. Users record water consumption using the Drink a Glass button.
6. The dashboard updates hydration progress and statistics.
7. Daily tracking data is stored locally in `water_data.json`.
8. A new daily tracking record is initialized when the date changes.

## ☁️ Deployment

AquaTrack can be deployed using Streamlit Community Cloud.

Deployment requirements:

- Push the project to a GitHub repository.
- Configure `app.py` as the main application file.
- Install dependencies from `requirements.txt`.
- Review desktop notification and data persistence limitations before public deployment.

**Important:** Plyer desktop notifications are intended for supported local desktop environments. They should not be assumed to work as browser notifications on Streamlit Cloud. The current JSON storage and global manager are also designed for a local single-user setup, not isolated multi-user cloud accounts.

Deployment guide: [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy).

## 🔮 Future Improvements

- Add browser-based push notifications.
- Implement user authentication and individual user profiles.
- Integrate SQLite or PostgreSQL for persistent data storage.
- Add weekly and monthly hydration analytics.
- Introduce hydration history and graphical reports.
- Add configurable glass sizes and water volume tracking in millilitres.
- Implement personalized hydration recommendations.
- Add notification sound and customization options.
- Improve multi-user support and cloud deployment.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Alok Pandit**

GitHub: [@rrrsahil](https://github.com/rrrsahil)

---

If you find AquaTrack useful, consider giving the repository a ⭐ on GitHub!