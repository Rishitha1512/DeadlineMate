
"""Custom tools for DeadlineMate."""

import csv
from datetime import date, timedelta
from pathlib import Path

from langchain_core.tools import tool

DATA_FILE = Path(__file__).parent / "data" / "deadlines.csv"


def read_deadlines():
    """Read assignment records from the CSV file."""
    with open(DATA_FILE, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


@tool
def upcoming_deadlines(days_ahead: int) -> str:
    """Find assignments due within the next specified number of days.
    Use this when the student asks about upcoming assignments or deadlines.
    days_ahead must be between 1 and 60.
    """
    if not 1 <= days_ahead <= 60:
        return "Please provide a number of days between 1 and 60."

    try:
        rows = read_deadlines()
    except (FileNotFoundError, OSError):
        return "Could not read the deadlines file."
    except Exception:
        return "The deadlines file could not be processed."

    today = date.today()
    end_date = today + timedelta(days=days_ahead)

    matches = []

    for row in rows:
        try:
            due_date = date.fromisoformat(row["due_date"])
        except (ValueError, KeyError):
            continue

        if today <= due_date <= end_date:
            matches.append((due_date, row))

    matches.sort(key=lambda item: item[0])

    if not matches:
        return f"No assignments are due in the next {days_ahead} days."

    results = []

    for due_date, row in matches:
        results.append(
            f"- {row['title']} ({row['subject']}) | "
            f"Due: {due_date} | "
            f"Hours needed: {row['hours_needed']} | "
            f"Priority: {row['priority']}"
        )

    return "\n".join(results)


@tool
def calculate_daily_hours(hours_needed: float, due_date: str) -> str:
    """Calculate the recommended daily study hours for an assignment.
    Use this when a student wants to know how much to study each day.
    due_date must use YYYY-MM-DD format.
    """
    if hours_needed <= 0:
        return "Hours needed must be greater than zero."

    try:
        deadline = date.fromisoformat(due_date)
    except ValueError:
        return "Invalid date. Please use YYYY-MM-DD format."

    today = date.today()

    if deadline < today:
        return "This deadline has already passed."

    days_remaining = max(1, (deadline - today).days)

    daily_hours = hours_needed / days_remaining

    return (
        f"Total study time: {hours_needed} hours.\n"
        f"Days available: {days_remaining}.\n"
        f"Recommended daily study time: "
        f"{daily_hours:.2f} hours per day.\n"
        f"This calculation spreads the work across the "
        f"remaining days, starting today."
    )


@tool
def draft_study_plan(
    title: str,
    subject: str,
    due_date: str,
    daily_hours: float
) -> str:
    """Draft a simple study plan for an assignment.
    Use this when a student asks for a study schedule or plan.
    This tool only drafts text; it never sends or saves anything.
    """
    if not title.strip() or not subject.strip():
        return "Assignment title and subject are required."

    if daily_hours <= 0:
        return "Daily study hours must be greater than zero."

    try:
        deadline = date.fromisoformat(due_date)
    except ValueError:
        return "Invalid date. Please use YYYY-MM-DD format."

    if deadline < date.today():
        return "Cannot create a plan for a deadline that has passed."

    days_remaining = max(1, (deadline - date.today()).days)

    daily_minutes = round(daily_hours * 60)
    session_one = daily_minutes // 2
    session_two = daily_minutes - session_one

    return f"""
STUDY PLAN: {title}

Subject: {subject}
Deadline: {deadline}
Days available: {days_remaining}
Daily study target: {daily_hours:.2f} hours

Suggested daily routine:
1. Session 1: {session_one} minutes - Learn concepts and understand the topic.
2. Short break: 10-15 minutes.
3. Session 2: {session_two} minutes - Practice, implement, or revise.
4. End-of-day review: Check your progress and identify unfinished work.

Final preparation:
- Review all completed work.
- Check for missing sections.
- Proofread and verify your submission.

This is a draft study plan. Adjust it according to your progress.
"""

# Only our three custom tools are included.
TOOLS = [
    upcoming_deadlines,
    calculate_daily_hours,
    draft_study_plan
]
