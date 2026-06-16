# Book-Stach-Logic
# 📚 Library Management System (Python GUI)

A desktop-based **Library Management System** built using Python's native `tkinter` library. This system simulates core library operations through an intuitive, frame-based Graphical User Interface (GUI), ensuring efficient navigation and responsive performance without the need for external dependencies.

---

## ✨ Features

### 📖 Book Sub-system
* **Add New Book:** Input dynamic details including Title, Author, Publisher, Price, Year of Publication, and Category.
* **Display Records:** View stored book information inside a dedicated text area.
* **Edit Book ID:** Update the unique identifier for existing book records.

### 💳 Borrowed Book Sub-system
* **Track Borrowings:** Record borrower names, borrowing dates, and expected return dates.
* **Dynamic Period Updates:** Easily modify the active borrowing period for any record.
* **Late Fee Calculator:** Automatically compute total overdue fees based on a customizable daily rate ($Total = Overdue\ Days \times Rate\ Per\ Day$).

---

## 🛠️ Technical Implementation

* **Architecture:** Built using an Object-Oriented Programming (OOP) approach with structured classes for each sub-system.
* **Interface Switching:** Implemented using standard `tkraise()` for seamless screen transitions within a single top-level window.
* **Layout Management:** Utilizing explicit `place()` absolute positioning for predictable widget placement.
* **User Feedback:** Integrates standard `messagebox` dialogs for real-time validation, error handling, and confirmation alerts.

---

## 🚀 How to Run

1. Make sure you have **Python 3.x** installed.
2. Clone this repository or download the source file.
3. Open your terminal/command prompt, navigate to the project directory, and run:

```bash
python LibrarySystem.py
