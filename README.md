# 🗂️ Lead Management System

A Python-based command-line application to track sales leads, manage follow-ups, and monitor pipeline status — built like a lightweight CRM tool.

---

## 📌 Problem Statement

Sales teams often lose track of leads, follow-up dates, and client status when managing manually using spreadsheets or notes. This project provides a structured, automated way to manage leads from first contact to deal closure.

## 🔨 What I Built

A menu-driven Python application with 6 features:

| Feature | Description |
|---------|-------------|
| Add New Lead | Capture lead details (name, company, email, phone, source, notes, follow-up date) |
| View All Leads | Display all leads in a clean tabular format |
| Update Status | Change lead status through the pipeline stages |
| Search Lead | Search by name, company, or email |
| Follow-Up Reminders | Show all leads with follow-ups due today |
| Summary Report | Pipeline overview — count of leads per status |

**Pipeline Stages:** New → Contacted → Interested → Negotiation → Closed / Lost

## 🛠️ Technologies Used

| Tool       | Purpose                              |
|------------|--------------------------------------|
| Python     | Core programming language            |
| csv module | Read/write lead data to CSV file     |
| datetime   | Date handling for follow-up tracking |
| os module  | File existence checks                |

## 📂 Project Structure

```
2_lead_management/
│
├── lead_manager.py   ← Main application (all 6 features)
├── leads.csv         ← Data file (auto-created, sample data included)
└── README.md
```

## ▶️ How to Run

1. Make sure Python 3 is installed
2. No extra libraries needed — uses only Python built-ins
3. Run the app:
   ```bash
   python lead_manager.py
   ```
4. Follow the menu options (1–7)

## 📋 Sample Menu

```
── MENU ──────────────────────────────────────
  1. Add New Lead
  2. View All Leads
  3. Update Lead Status
  4. Search Lead
  5. Follow-Ups Due Today
  6. Summary Report
  7. Exit
```

## 💡 What I Learned

- File handling with Python's built-in `csv` module
- Structuring a menu-driven command-line application
- Data validation and status management logic
- Thinking about real business workflows (CRM pipeline stages)
- Organizing code into clear, single-purpose functions

---

**Author:** G. Sai Kiran | B.Tech ECE, IIIT Sri City
