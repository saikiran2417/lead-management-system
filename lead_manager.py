# ============================================================
# Lead Management System
# Author : G. Sai Kiran
# Purpose: Track leads, follow-ups, and client status using
#          Python and CSV — similar to a basic CRM
# ============================================================

import csv
import os
from datetime import datetime

# ── FILE PATH ─────────────────────────────────────────────────
LEADS_FILE = "leads.csv"

# These are the column headers for our CSV file
HEADERS = ["Lead_ID", "Name", "Company", "Email", "Phone",
           "Status", "Source", "Notes", "Follow_Up_Date", "Added_On"]

# Valid status options a lead can have
VALID_STATUSES = ["New", "Contacted", "Interested", "Negotiation", "Closed", "Lost"]


# ── HELPER: GET TODAY'S DATE ──────────────────────────────────
def today():
    """Returns current date as a string in YYYY-MM-DD format."""
    return datetime.today().strftime("%Y-%m-%d")


# ── HELPER: LOAD ALL LEADS ────────────────────────────────────
def load_leads():
    """
    Reads the CSV file and returns a list of lead dictionaries.
    If the file doesn't exist, returns an empty list.
    """
    if not os.path.exists(LEADS_FILE):
        return []
    with open(LEADS_FILE, "r", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


# ── HELPER: SAVE ALL LEADS ────────────────────────────────────
def save_leads(leads):
    """
    Writes the full list of leads back to the CSV file.
    Overwrites existing content each time (simple approach).
    """
    with open(LEADS_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()        # write column headers first
        writer.writerows(leads)     # write all lead rows


# ── HELPER: GENERATE NEXT LEAD ID ────────────────────────────
def next_id(leads):
    """
    Looks at existing leads and returns the next ID number.
    Example: if max ID is L005, returns L006.
    """
    if not leads:
        return "L001"
    # Extract numbers from IDs like "L001", sort, take the highest
    ids = [int(lead["Lead_ID"][1:]) for lead in leads]
    return f"L{max(ids) + 1:03d}"


# ══════════════════════════════════════════════════════════════
# FEATURE 1 — ADD A NEW LEAD
# ══════════════════════════════════════════════════════════════
def add_lead():
    """
    Collects lead information from the user and saves it.
    Each lead gets a unique ID and a timestamp.
    """
    print("\n── ADD NEW LEAD ──────────────────────────────")
    leads = load_leads()

    # Collect basic lead info from user
    name        = input("Contact Name      : ").strip()
    company     = input("Company           : ").strip()
    email       = input("Email             : ").strip()
    phone       = input("Phone             : ").strip()
    source      = input("Lead Source (e.g. LinkedIn, Referral, Cold Call): ").strip()
    notes       = input("Notes             : ").strip()
    follow_up   = input("Follow-up Date (YYYY-MM-DD, or press Enter to skip): ").strip()

    # Create the lead as a dictionary
    lead = {
        "Lead_ID"       : next_id(leads),
        "Name"          : name,
        "Company"       : company,
        "Email"         : email,
        "Phone"         : phone,
        "Status"        : "New",        # all new leads start as "New"
        "Source"        : source,
        "Notes"         : notes,
        "Follow_Up_Date": follow_up if follow_up else "Not Set",
        "Added_On"      : today()
    }

    leads.append(lead)
    save_leads(leads)
    print(f"\n✅ Lead added successfully! ID: {lead['Lead_ID']}")


# ══════════════════════════════════════════════════════════════
# FEATURE 2 — VIEW ALL LEADS
# ══════════════════════════════════════════════════════════════
def view_leads():
    """
    Displays all leads in a formatted table.
    Shows: ID, Name, Company, Status, Follow-up Date.
    """
    leads = load_leads()

    if not leads:
        print("\n⚠️  No leads found. Add some first.")
        return

    print("\n── ALL LEADS ─────────────────────────────────")
    print(f"{'ID':<6} {'Name':<18} {'Company':<18} {'Status':<14} {'Follow-Up':<12}")
    print("-" * 72)

    for lead in leads:
        print(f"{lead['Lead_ID']:<6} "
              f"{lead['Name']:<18} "
              f"{lead['Company']:<18} "
              f"{lead['Status']:<14} "
              f"{lead['Follow_Up_Date']:<12}")

    print(f"\nTotal Leads: {len(leads)}")


# ══════════════════════════════════════════════════════════════
# FEATURE 3 — UPDATE LEAD STATUS
# ══════════════════════════════════════════════════════════════
def update_status():
    """
    Finds a lead by ID and lets the user change its status.
    Status options: New, Contacted, Interested, Negotiation, Closed, Lost.
    """
    print("\n── UPDATE LEAD STATUS ────────────────────────")
    leads = load_leads()

    lead_id = input("Enter Lead ID to update (e.g. L003): ").strip().upper()

    # Search for the lead with matching ID
    found = False
    for lead in leads:
        if lead["Lead_ID"] == lead_id:
            found = True
            print(f"\nLead Found: {lead['Name']} — {lead['Company']}")
            print(f"Current Status: {lead['Status']}")
            print(f"Options: {', '.join(VALID_STATUSES)}")

            new_status = input("New Status: ").strip().title()

            if new_status not in VALID_STATUSES:
                print(f"❌ Invalid status. Choose from: {', '.join(VALID_STATUSES)}")
                return

            lead["Status"] = new_status   # update the status
            save_leads(leads)
            print(f"✅ Status updated to '{new_status}' for {lead['Name']}")
            break

    if not found:
        print(f"❌ No lead found with ID: {lead_id}")


# ══════════════════════════════════════════════════════════════
# FEATURE 4 — SEARCH LEADS
# ══════════════════════════════════════════════════════════════
def search_lead():
    """
    Searches across Name, Company, and Email fields.
    Displays all matching leads.
    """
    print("\n── SEARCH LEADS ──────────────────────────────")
    leads = load_leads()

    keyword = input("Search by name / company / email: ").strip().lower()

    # Filter: check if keyword appears in any of the 3 fields
    results = [
        lead for lead in leads
        if keyword in lead["Name"].lower()
        or keyword in lead["Company"].lower()
        or keyword in lead["Email"].lower()
    ]

    if not results:
        print(f"⚠️  No leads found matching '{keyword}'")
        return

    print(f"\nFound {len(results)} result(s):")
    print("-" * 72)
    for lead in results:
        print(f"ID      : {lead['Lead_ID']}")
        print(f"Name    : {lead['Name']}")
        print(f"Company : {lead['Company']}")
        print(f"Email   : {lead['Email']}")
        print(f"Phone   : {lead['Phone']}")
        print(f"Status  : {lead['Status']}")
        print(f"Source  : {lead['Source']}")
        print(f"Notes   : {lead['Notes']}")
        print(f"Follow-Up: {lead['Follow_Up_Date']}")
        print("-" * 72)


# ══════════════════════════════════════════════════════════════
# FEATURE 5 — FOLLOW-UP REMINDERS
# ══════════════════════════════════════════════════════════════
def follow_up_today():
    """
    Checks which leads have a follow-up scheduled for today's date.
    Useful for daily check-in at the start of the work day.
    """
    leads = load_leads()
    due = [lead for lead in leads if lead["Follow_Up_Date"] == today()]

    print(f"\n── FOLLOW-UPS DUE TODAY ({today()}) ──────────")
    if not due:
        print("✅ No follow-ups scheduled for today.")
        return

    for lead in due:
        print(f"  🔔 {lead['Lead_ID']} | {lead['Name']} — {lead['Company']} | Status: {lead['Status']}")


# ══════════════════════════════════════════════════════════════
# FEATURE 6 — SUMMARY REPORT
# ══════════════════════════════════════════════════════════════
def summary_report():
    """
    Shows a count of leads grouped by status.
    Gives a quick overview of pipeline health.
    """
    leads = load_leads()

    if not leads:
        print("\n⚠️  No leads to report on.")
        return

    print("\n── LEAD PIPELINE SUMMARY ─────────────────────")
    print(f"Total Leads: {len(leads)}\n")

    # Count how many leads are in each status
    status_counts = {}
    for lead in leads:
        status = lead["Status"]
        status_counts[status] = status_counts.get(status, 0) + 1

    # Display each status with a simple bar
    for status in VALID_STATUSES:
        count = status_counts.get(status, 0)
        bar = "■" * count
        print(f"  {status:<14}: {bar} ({count})")


# ══════════════════════════════════════════════════════════════
# MAIN MENU
# ══════════════════════════════════════════════════════════════
def main():
    """Main loop — shows the menu and calls the right function."""
    print("\n" + "=" * 50)
    print("      LEAD MANAGEMENT SYSTEM")
    print("      Author: G. Sai Kiran")
    print("=" * 50)

    while True:
        print("\n── MENU ──────────────────────────────────────")
        print("  1. Add New Lead")
        print("  2. View All Leads")
        print("  3. Update Lead Status")
        print("  4. Search Lead")
        print("  5. Follow-Ups Due Today")
        print("  6. Summary Report")
        print("  7. Exit")
        print("──────────────────────────────────────────────")

        choice = input("Choose option (1-7): ").strip()

        if   choice == "1": add_lead()
        elif choice == "2": view_leads()
        elif choice == "3": update_status()
        elif choice == "4": search_lead()
        elif choice == "5": follow_up_today()
        elif choice == "6": summary_report()
        elif choice == "7":
            print("\n👋 Exiting. Good luck with your leads!")
            break
        else:
            print("❌ Invalid choice. Please enter 1–7.")


# ── ENTRY POINT ───────────────────────────────────────────────
if __name__ == "__main__":
    main()
