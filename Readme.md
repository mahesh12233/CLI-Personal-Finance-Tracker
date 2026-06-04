# 💰 CLI Personal Finance Tracker

A simple terminal-based finance tracker built with Python.
Add, view, and delete income/expense transactions — all saved locally to a CSV file.

---

## 📌 Features

- Add income or expense transactions with date, category, amount, and optional note
- Choose from predefined categories for both income and expenses
- View full transaction history in a clean, formatted table
- Delete single or multiple transactions at once
- undo last transaction
- Data saved locally in `transactions.csv` — no database, no internet needed

---

## 🛠️ Tech Used

- Python 3
- `csv` module — file read/write
- `datetime` module — automatic date handling
- `os` module — file existence check
- No external libraries required

---

## ▶️ How to Run

```bash
python finance_tracker.py
```

No installation needed. Just Python 3.

---

## 📁 File Structure

```
finance-tracker/
│
├── finance_tracker.py       ← main program
├── transactions.csv         ← auto-created on first run
└── README.md
```

---

## 📂 CSV Format

| Date | Type | Category | Amount | Note |
|------|------|----------|--------|------|
| 2025-06-04 | expense | Food | 150.0 | lunch |
| 2025-06-04 | income | Freelance | 5000.0 | logo design |

---

## 💡 What I Learned Building This

- Reading and writing files using Python's built-in `open()` and string operations
- Input validation with `while True` loops and `try/except`
- Formatting terminal output with f-string alignment (`:<12`, `:>10`)
- Handling edge cases like missing fields in old CSV records
- Structuring a multi-function CLI program from scratch

---

## 🚧 Planned Improvements

- [ ] Monthly summary with income vs expense breakdown
- [ ] Search/filter transactions by category or date range
- [ ] Export summary as a formatted report
- [ ] Add color to terminal output using `colorama`

---

## 👤 Author

**Mahesh Palve**  
2nd Year B.Tech IT — AVCOE  
[LinkedIn](https://www.linkedin.com/in/maheshpalve-99a586381)  
[GitHub](https://github.com/mahesh12233)