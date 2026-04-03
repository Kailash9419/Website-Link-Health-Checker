# 🔗 Link Health Checker (Playwright + Python)

A powerful CLI-based automation tool to scan websites and detect broken links (404, 500, etc.).

---

## 🚀 Features

* 🔍 Extracts all `<a>` links from a webpage
* 🔗 Converts relative URLs to absolute
* ⚡ Fast HTTP status checking (no page reload)
* 📊 Generates detailed CSV reports with timestamps
* 🎨 Colored console output (success / error)
* 📈 Progress bar for real-time tracking
* 💻 CLI support (run directly from terminal)

---

## 🛠️ Tech Stack

* Python
* Playwright
* tqdm (progress bar)
* pandas (report generation)
* colorama (colored logs)

---

## 📦 Installation

```bash
git clone https://github.com/your-username/link-health-checker.git
cd link-health-checker

pip install -r requirements.txt
playwright install
```

---

## ▶️ Usage

### 🔹 Run via CLI

```bash
python main.py https://example.com
```

---

## 📊 Output

* ✅ Console logs (OK / Broken links with status codes)
* 📁 CSV report saved in `reports/` folder
* 🕒 Timestamped report files

Example:

```bash
report_2026-04-03_12-30-10.csv
```

---

## 💡 Use Cases

* SEO audits
* QA testing
* Website maintenance
* Freelancing automation projects

---

## 📁 Project Structure

```
link-health-checker/
│
├── main.py
├── checker.py
├── utils.py
├── requirements.txt
├── README.md
├── .gitignore
└── reports/
```

---

## ⚠️ Important Notes

* Always include `http://` or `https://` in the URL
* Only scans links from the provided page (not full site crawl yet)

---

## 🔮 Future Improvements

* 🚀 Async support (10x faster)
* 🌐 Full website crawling
* 📧 Email / Telegram alerts
* 🖥️ GUI dashboard
* 📦 Convert to pip installable CLI tool

---

## 🤝 Contributing

Feel free to fork this repo and improve it!

---

⭐ Star this repo if you found it useful!
