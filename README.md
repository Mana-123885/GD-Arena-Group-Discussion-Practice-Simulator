# 🎤 GD Arena – Group Discussion Practice Simulator

A premium Python Tkinter desktop application for simulating and evaluating Group Discussion (GD) sessions. Built as a student-friendly mini project with a modern, polished UI.

---

## 📌 About the Project

**GD Arena** is a communication practice tool that lets users set up a group discussion session, assign participants, select discussion topics, and evaluate each speaker's performance in real time. It generates a complete session report with rankings and special awards.

This project is designed to be:
- **Educational** — every line of code includes a plain-English comment
- **Beginner-Friendly** — uses only standard Python concepts (lists, dicts, tuples, loops, functions, classes)
- **Presentation-Ready** — clean architecture and polished UI suitable for academic demonstrations

---

## ✨ Features

| Feature | Description |
|---|---|
| 🏠 **Welcome Screen** | Branded landing page with app title, tagline, and quick-start navigation |
| 👥 **Participant Setup** | Spinbox to select 1–10 participants, editable name fields with scroll support |
| 🔀 **Speaking Order** | Toggle between Sequential or Random (shuffled) order via custom card selectors |
| 📋 **Topic Selection** | Browse 12 categories with 100+ discussion topics, or generate a random pick |
| 🎙️ **Live Discussion Arena** | Real-time speaker dashboard with notes entry, word/character counter, and grading sliders |
| ⏱️ **Manual Timer** | 60-second countdown with Start/Pause toggle, color-pulsing warnings (Gold → Red) |
| 📊 **Results Dashboard** | Ranked leaderboard, collapsible score breakdown cards with animated progress bars |
| 🏆 **Special Awards** | Auto-calculated: Best Speaker, Most Active, Best Opener, Best Conclusion |
| 💾 **Export Report** | Saves a detailed `gd_session_results.txt` file with full session data |
| 💡 **GD Tips Screen** | Curated speaking phrases and discussion strategies for practice |

---

## 🎨 Visual Design

The interface follows a **premium card-based light mode** aesthetic:

| Token | Hex Code | Usage |
|---|---|---|
| BG_PRIMARY | `#FDF6F0` | Warm blush ivory — main background |
| BG_CARD | `#FFFFFF` | White — card surfaces |
| BG_ACCENT1 | `#EDE9F8` | Soft lavender — sidebars and panels |
| BG_ACCENT2 | `#E8F4F2` | Mint wash — highlight sections |
| BG_ACCENT3 | `#FEF0E6` | Peach wash — warm accent cards |
| BTN_PRIMARY | `#6C5CE7` | Rich violet — primary action buttons |
| BTN_SUCCESS | `#00B894` | Mint green — confirm/start buttons |
| BTN_DANGER | `#D63031` | Coral red — end/exit buttons |
| TEXT_DARK | `#2D3436` | Dark charcoal — headings |

---

## 📂 Topic Categories

The app includes **12 built-in categories** with over **100 discussion topics**:

1. **Social** — Social media impact, youth development, family relations
2. **Technology** — AI, cryptocurrency, VR, robotics, electric vehicles
3. **Business** — Gig economy, e-commerce, freelancing, globalization
4. **Education** — Online vs classroom learning, NEP, skill-based education
5. **Social Issues** — Gender equality, mental health, cyberbullying, poverty
6. **Abstract** — Philosophical debates (time, money, success, failure)
7. **Current Affairs** — Digital India, climate change, women empowerment
8. **Political Topics** — Democracy, elections, freedom of speech, corruption
9. **Environment** — Pollution, conservation, sustainable development
10. **Youth & Career** — Jobs, communication skills, brain drain, internships
11. **Ethical & Moral Topics** — Privacy, empathy, corporate responsibility
12. **Creative GD Topics** — Hypothetical and imaginative scenarios

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.x |
| GUI Framework | Tkinter + ttk (standard library) |
| External Dependencies | **None** — runs with a vanilla Python installation |

---

## 🚀 How to Run

1. Make sure **Python 3.x** is installed on your system.
2. Navigate to the project folder:
   ```
   cd "Python Mini project"
   ```
3. Run the application:
   ```
   python main.py
   ```

No package installation or virtual environment is required.

---

## 📁 Project Structure

```
Python Mini project/
├── main.py                  # Complete application source code (~1480 lines)
├── README.md                # This file
└── gd_session_results.txt   # Generated after exporting a session report
```

---

## 🧠 Python Concepts Used

This project demonstrates the following concepts suitable for a student presentation:

- **Tkinter Widgets** — Labels, Buttons, Frames, Entry, Text, Spinbox, Scale, Canvas, Scrollbar, Listbox
- **Classes & OOP** — `GDArenaApp` controller class with method-based screen builders
- **Lists** — Participant names, turn order sequences
- **Tuples** — Immutable constants (`CATEGORIES`, `CRITERIA`)
- **Dictionaries** — Topic database, participant scores, session awards
- **Loops** — `for` loops for dynamic widget generation and data processing
- **Conditionals** — Input validation, timer state checks, toggle logic
- **Functions** — Reusable helpers (`make_button`, `create_card`)
- **File I/O** — Writing session reports to `.txt` files
- **Event Binding** — `<Button-1>`, `<Enter>`, `<Leave>`, `<KeyRelease>`, `<Configure>`
- **`root.after()` Scheduling** — Timer countdown, progress bar animations, card flash effects

---

## 📝 Evaluation Criteria

Each participant is graded on **5 criteria** using interactive sliders (scale 1–5):

| Criteria | What It Measures |
|---|---|
| Clarity | Speaking clear, logical thoughts |
| Relevance | Staying focused on the core topic |
| Confidence | Expressing thoughts with assurance |
| Participation | Contributing actively to the discussion |
| Teamwork | Building on others' ideas and listening |

---

## 📜 License

This project is created for **educational purposes**. Free to use, modify, and present.

---

> Built with ❤️ using Python & Tkinter
