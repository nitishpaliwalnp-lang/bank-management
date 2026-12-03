import json
import random
import string
from pathlib import Path

import streamlit as st

# ---------------------------------------------------------------------------
# Data layer (same data.json format as the original console program)
# ---------------------------------------------------------------------------
DB_FILE = Path(__file__).parent / "data.json"
MAX_DEPOSIT = 10000


def load_data() -> list:
    try:
        return json.loads(DB_FILE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data(data: list) -> None:
    DB_FILE.write_text(json.dumps(data, indent=2))


def generate_account_no(existing: set) -> str:
    while True:
        chars = (
            random.choices(string.digits, k=3)
            + random.choices(string.ascii_letters, k=2)
            + random.choices("!@#$%^&*()", k=2)
        )
        random.shuffle(chars)
        account_no = "".join(chars)
        if account_no not in existing:
            return account_no


def find_user(data: list, account_no: str, pin: str):
    """Return the matching account dict, or None."""
    if not pin.isdigit():
        return None
    for acc in data:
        if acc["accountNo."] == account_no.strip() and acc["pin"] == int(pin):
            return acc
    return None


# ---------------------------------------------------------------------------
# Look and feel
# ---------------------------------------------------------------------------
st.set_page_config(page_title="Ledger Bank", page_icon="🏦", layout="centered")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Newsreader:wght@500;600&family=Public+Sans:wght@400;500;600&display=swap');

    :root {
        --ink: #1b2a41;
        --teal: #0f766e;
        --sand: #f6f4ef;
        --line: #d9d5cb;
    }
    html, body, [class*="st-"], .stApp {
        font-family: 'Public Sans', system-ui, sans-serif;
    }
    h1, h2, h3 {
        font-family: 'Newsreader', Georgia, serif !important;
        color: var(--ink);
        letter-spacing: -0.01em;
    }
    .block-container { max-width: 760px; padding-top: 2.5rem; }
    .balance-card {
        background: var(--ink);
        color: #fff;
        border-radius: 10px;
        padding: 1.4rem 1.6rem;
        margin: 0.5rem 0 1.2rem 0;
    }
    .balance-card .label { font-size: 0.85rem; opacity: 0.75; }
    .balance-card .amount {
        font-family: 'Newsreader', Georgia, serif;
        font-size: 2.6rem;
        line-height: 1.1;
    }
    .balance-card .holder { margin-top: 0.6rem; font-size: 0.95rem; opacity: 0.9; }
    div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
        background: var(--teal);
        color: #fff;
        border: none;
        border-radius: 6px;
        font-weight: 600;
        padding: 0.5rem 1.4rem;
    }
    div.stButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {
        background: #0b5c56;
        color: #fff;
    }
    div.stButton > button:focus-visible,
    div[data-testid="stFormSubmitButton"] > button:focus-visible {
        outline: 3px solid #99e0d8;
        outline-offset: 2px;
    }
    section[data-testid="stSidebar"] { background: var(--sand); }
    </style>
    """,
    unsafe_allow_html=True,
)


def balance_card(acc: dict) -> None:
    st.markdown(
        f"""
        <div class="balance-card">
            <div class="label">Current balance</div>
            <div class="amount">₹{acc['balance']:,}</div>
            <div class="holder">{acc['name']} &nbsp;|&nbsp; {acc['accountNo.']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def credentials(prefix: str):
    """Account number + PIN inputs shared by most forms."""
    c1, c2 = st.columns([3, 2])
    account_no = c1.text_input("Account number", key=f"{prefix}_acc")
    pin = c2.text_input("4-digit PIN", type="password", max_chars=4, key=f"{prefix}_pin")
    return account_no, pin


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
def page_create():
    st.header("Open an account")
    st.caption("You must be 18 or older. Your PIN must be exactly 4 digits.")

    with st.form("create_form"):
        name = st.text_input("Full name")
        c1, c2 = st.columns(2)
        age = c1.number_input("Age", min_value=0, max_value=120, value=18, step=1)
        contact = c2.text_input("Contact number")
        email = st.text_input("Email address")
        pin = st.text_input("Choose a 4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Open account")

    if not submitted:
        return

    errors = []
    if not name.strip():
        errors.append("Enter your name.")
    if age < 18:
        errors.append("You must be at least 18 to open an account.")
    if not contact.strip().isdigit():
        errors.append("Contact number must contain digits only.")
    if "@" not in email:
        errors.append("Enter a valid email address.")
    if not (pin.isdigit() and len(pin) == 4):
        errors.append("PIN must be exactly 4 digits.")

    if errors:
        for e in errors:
            st.error(e)
        return

    data = load_data()
    info = {
        "name": name.strip(),
        "age": int(age),
        "contact": int(contact),
        "email": email.strip(),
        "pin": int(pin),
        "accountNo.": generate_account_no({a["accountNo."] for a in data}),
        "balance": 0,
    }
    data.append(info)
    save_data(data)

    st.success("Account created. Save your account number: you need it to sign in.")
    st.code(info["accountNo."], language=None)


def page_deposit():
    st.header("Deposit money")
    with st.form("deposit_form"):
        account_no, pin = credentials("dep")
        amount = st.number_input(
            f"Amount (up to ₹{MAX_DEPOSIT:,} per deposit)", min_value=0, step=100
        )
        submitted = st.form_submit_button("Deposit")

    if not submitted:
        return

    data = load_data()
    user = find_user(data, account_no, pin)
    if user is None:
        st.error("Account number or PIN is incorrect.")
    elif amount <= 0:
        st.error("Enter an amount greater than 0.")
    elif amount > MAX_DEPOSIT:
        st.error(f"The maximum deposit is ₹{MAX_DEPOSIT:,}.")
    else:
        user["balance"] += int(amount)
        save_data(data)
        st.success(f"₹{int(amount):,} deposited.")
        balance_card(user)


def page_withdraw():
    st.header("Withdraw money")
    with st.form("withdraw_form"):
        account_no, pin = credentials("wd")
        amount = st.number_input("Amount", min_value=0, step=100)
        submitted = st.form_submit_button("Withdraw")

    if not submitted:
        return

    data = load_data()
    user = find_user(data, account_no, pin)
    if user is None:
        st.error("Account number or PIN is incorrect.")
    elif amount <= 0:
        st.error("Enter an amount greater than 0.")
    elif amount > user["balance"]:
        st.error(f"Insufficient funds. Your balance is ₹{user['balance']:,}.")
    else:
        user["balance"] -= int(amount)
        save_data(data)
        st.success(f"₹{int(amount):,} withdrawn.")
        balance_card(user)


def page_details():
    st.header("Account details")
    with st.form("details_form"):
        account_no, pin = credentials("det")
        submitted = st.form_submit_button("Show details")

    if not submitted:
        return

    user = find_user(load_data(), account_no, pin)
    if user is None:
        st.error("Account number or PIN is incorrect.")
        return

    balance_card(user)
    st.table(
        {
            "Name": user["name"],
            "Age": user["age"],
            "Contact": user["contact"],
            "Email": user["email"],
        }
    )


def page_update():
    st.header("Update details")
    st.caption("Leave a field empty to keep it as it is. Account number and balance can't be changed.")

    with st.form("update_form"):
        account_no, pin = credentials("upd")
        st.divider()
        new_name = st.text_input("New name")
        c1, c2 = st.columns(2)
        new_age = c1.text_input("New age")
        new_contact = c2.text_input("New contact number")
        new_email = st.text_input("New email address")
        new_pin = st.text_input("New 4-digit PIN", type="password", max_chars=4)
        submitted = st.form_submit_button("Save changes")

    if not submitted:
        return

    data = load_data()
    user = find_user(data, account_no, pin)
    if user is None:
        st.error("Account number or PIN is incorrect.")
        return

    errors = []
    if new_age and not (new_age.isdigit() and int(new_age) >= 18):
        errors.append("Age must be a number, 18 or above.")
    if new_contact and not new_contact.isdigit():
        errors.append("Contact number must contain digits only.")
    if new_email and "@" not in new_email:
        errors.append("Enter a valid email address.")
    if new_pin and not (new_pin.isdigit() and len(new_pin) == 4):
        errors.append("PIN must be exactly 4 digits.")
    if errors:
        for e in errors:
            st.error(e)
        return

    if new_name.strip():
        user["name"] = new_name.strip()
    if new_age:
        user["age"] = int(new_age)
    if new_contact:
        user["contact"] = int(new_contact)
    if new_email.strip():
        user["email"] = new_email.strip()
    if new_pin:
        user["pin"] = int(new_pin)

    save_data(data)  # the original console version never saved here
    st.success("Details updated.")


def page_delete():
    st.header("Close account")
    st.warning("Closing an account permanently removes it and its balance.")

    with st.form("delete_form"):
        account_no, pin = credentials("del")
        confirm = st.checkbox("I want to close this account")
        submitted = st.form_submit_button("Close account")

    if not submitted:
        return

    data = load_data()
    user = find_user(data, account_no, pin)
    if user is None:
        st.error("Account number or PIN is incorrect.")
    elif not confirm:
        st.info("Tick the box to confirm. Nothing was deleted.")
    else:
        data.remove(user)
        save_data(data)
        st.success("Account closed.")


# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------
PAGES = {
    "Open an account": page_create,
    "Deposit": page_deposit,
    "Withdraw": page_withdraw,
    "Account details": page_details,
    "Update details": page_update,
    "Close account": page_delete,
}

st.sidebar.title("Ledger Bank")
choice = st.sidebar.radio("What would you like to do?", list(PAGES.keys()))
PAGES[choice]()