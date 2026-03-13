import re
import pdfplumber


def extract_text_from_pdf(uploaded_file):
    """
    Extract raw text from an uploaded PDF file.
    """
    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


def extract_first_dollar_amount(text):
    """
    Finds the first dollar amount in text.
    Example matches: $1,200.00 or 1200.00
    """
    pattern = r"\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)"
    match = re.search(pattern, text)

    if match:
        value = match.group(1).replace(",", "")
        return float(value)

    return None


def extract_income_from_paystub(text):
    """
    Very simple paystub income extraction.
    Looks for keywords near pay values.
    """
    patterns = [
        r"Net Pay[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)",
        r"Gross Pay[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)",
        r"Pay Amount[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1).replace(",", ""))

    return None


def extract_rent_amount(text):
    """
    Looks for rent-related amount.
    """
    patterns = [
        r"Rent[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)",
        r"Amount Paid[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)",
        r"Monthly Rent[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1).replace(",", ""))

    return None


def extract_utility_amount(text):
    """
    Looks for utility bill amount.
    """
    patterns = [
        r"Amount Due[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)",
        r"Total Due[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)",
        r"Current Charges[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1).replace(",", ""))

    return None


def extract_phone_amount(text):
    """
    Looks for phone bill amount.
    """
    patterns = [
        r"Amount Due[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)",
        r"Total Due[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)",
        r"Payment Due[:\s]*\$?\s?(\d{1,3}(?:,\d{3})*(?:\.\d{2})|\d+(?:\.\d{2})?)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1).replace(",", ""))

    return None