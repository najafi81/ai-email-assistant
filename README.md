# AI Email Assistant with Python

A Python AI automation project that reads Gmail emails, analyzes them using AI logic, classifies emails, generates suggested replies, and stores the results in Google Sheets.

---

## Features

- Read recent Gmail emails
- Analyze emails with AI logic
- Categorize emails automatically
- Detect priority level
- Generate suggested replies
- Save results to Google Sheets
- OAuth2 authentication
- Error handling
- Automation workflow

---

## Technologies Used

- Python
- Gmail API
- Google Sheets API
- OAuth2
- python-dotenv
- Mock AI Logic
- Git
- GitHub

---

## Project Structure

```text
ai-email-assistant/
├── screenshots/
│   ├── program-run.png
│   └── google-sheet-ai-output.png
├── main.py
├── credentials.json
├── token.json
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/najafi81/ai-email-assistant.git
```

Go to project directory:

```bash
cd ai-email-assistant
```

Create virtual environment:

```bash
python3 -m venv venv
```

Activate virtual environment:

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Google Cloud Setup

Enable these APIs in Google Cloud Console:

- Gmail API
- Google Sheets API

Create OAuth credentials:

```text
OAuth Client ID → Desktop App
```

Download:

```text
credentials.json
```

and place it inside the project directory.

---

## Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key
SPREADSHEET_ID=your_google_sheet_id
SHEET_NAME=Sheet1
MAX_EMAILS=5
```

---

## Google Sheet Setup

Create a Google Sheet with these columns:

| Date | From | Subject | Category | Priority | Summary | Suggested Reply |
|---|---|---|---|---|---|---|

---

## Usage

Run the program:

```bash
python3 main.py
```

The program will:

1. Read Gmail emails
2. Analyze email content
3. Categorize emails
4. Detect priority
5. Generate suggested replies
6. Save analysis results to Google Sheets

---

## AI Email Categories

The system can classify emails into:

- Customer Inquiry
- Support Request
- Sales Lead
- Spam / Irrelevant
- Other

---

## Mock AI Logic

This project currently uses mock AI logic for testing without OpenAI billing.

Future versions can integrate:

- OpenAI API
- GPT models
- Structured Outputs
- Function Calling
- Embeddings
- RAG systems

---

## Screenshots

### Program Execution

![Program Run](screenshots/program-run.png)

### Google Sheet AI Output

![Google Sheet Output](screenshots/google-sheet-ai-output.png)

---

## Security Notes

These files should NOT be uploaded to GitHub:

```text
.env
credentials.json
token.json
venv/
__pycache__/
*.docx
```

---

## Future Improvements

- Real OpenAI API integration
- Email summarization
- Auto email replies
- Function Calling
- AI agent workflows
- Vector search
- RAG integration
- CRM integration

---

## Author

Meisam

GitHub:
https://github.com/najafi81
