import os
from email.utils import parsedate_to_datetime

from dotenv import load_dotenv

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


load_dotenv()

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/spreadsheets",
]

SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")
SHEET_NAME = os.getenv("SHEET_NAME", "Sheet1")
MAX_EMAILS = int(os.getenv("MAX_EMAILS", "5"))


def get_google_credentials():
    """Create or refresh Google OAuth credentials."""
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists("credentials.json"):
                raise FileNotFoundError("credentials.json not found.")

            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token_file:
            token_file.write(creds.to_json())

    return creds


def get_header(headers, name):
    """Extract a specific Gmail header."""
    for header in headers:
        if header.get("name", "").lower() == name.lower():
            return header.get("value", "")

    return ""


def read_recent_emails(gmail_service):
    """Read recent Gmail emails."""
    results = gmail_service.users().messages().list(
        userId="me",
        labelIds=["INBOX"],
        maxResults=MAX_EMAILS
    ).execute()

    messages = results.get("messages", [])
    emails = []

    for message in messages:
        msg = gmail_service.users().messages().get(
            userId="me",
            id=message["id"],
            format="metadata",
            metadataHeaders=["From", "Subject", "Date"]
        ).execute()

        headers = msg.get("payload", {}).get("headers", [])

        sender = get_header(headers, "From")
        subject = get_header(headers, "Subject")
        date_raw = get_header(headers, "Date")
        snippet = msg.get("snippet", "")

        try:
            date_value = parsedate_to_datetime(date_raw).strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            date_value = date_raw

        emails.append({
            "date": date_value,
            "from": sender,
            "subject": subject,
            "snippet": snippet
        })

    return emails


def analyze_email_with_ai(email):
    """Mock AI analysis for testing without OpenAI API billing."""
    text = f"{email['subject']} {email['snippet']}".lower()

    if "price" in text or "quote" in text or "buy" in text:
        category = "Sales Lead"
        priority = "High"
    elif "problem" in text or "issue" in text or "error" in text:
        category = "Support Request"
        priority = "High"
    elif "meeting" in text or "schedule" in text:
        category = "Customer Inquiry"
        priority = "Medium"
    elif "unsubscribe" in text or "promotion" in text:
        category = "Spam / Irrelevant"
        priority = "Low"
    else:
        category = "Other"
        priority = "Medium"

    return {
        "category": category,
        "priority": priority,
        "summary": email["snippet"][:120],
        "suggested_reply": "Thank you for your email. I will review it and get back to you soon."
    }


def save_to_google_sheet(sheets_service, rows):
    """Append analyzed email rows to Google Sheet."""
    if not SPREADSHEET_ID:
        raise ValueError("SPREADSHEET_ID is missing in .env file.")

    if not rows:
        print("No rows to save.")
        return

    range_name = f"{SHEET_NAME}!A:G"

    body = {
        "values": rows
    }

    sheets_service.spreadsheets().values().append(
        spreadsheetId=SPREADSHEET_ID,
        range=range_name,
        valueInputOption="USER_ENTERED",
        insertDataOption="INSERT_ROWS",
        body=body
    ).execute()

    print(f"{len(rows)} mock AI-analyzed emails saved to Google Sheet.")


def main():
    """Main workflow."""
    try:
        creds = get_google_credentials()

        gmail_service = build("gmail", "v1", credentials=creds)
        sheets_service = build("sheets", "v4", credentials=creds)

        emails = read_recent_emails(gmail_service)

        rows = []

        for email in emails:
            analysis = analyze_email_with_ai(email)

            rows.append([
                email["date"],
                email["from"],
                email["subject"],
                analysis["category"],
                analysis["priority"],
                analysis["summary"],
                analysis["suggested_reply"],
            ])

        save_to_google_sheet(sheets_service, rows)

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
