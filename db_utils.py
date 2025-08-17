"""
db_utils.py

This module manages payment records using a CSV file located in the same directory as this script.
The CSV file is named 'payments.csv' and must have the following columns:
    - transaction_id: Unique identifier for each payment (string)
    - amount: Payment amount (float)
    - status: Payment status (string, e.g., 'Pending', 'Cancelled', etc.)
    - date: ISO formatted date string (YYYY-MM-DD)
    - customer_reference: Optional customer reference (string)

If 'payments.csv' does not exist, it will be created automatically.
Ensure the application has read/write permissions for the directory.
"""

from datetime import datetime
import csv
import os

# Fake payment database

CSV_FILE = os.path.join(os.path.dirname(__file__), "payments.csv")

def read_payments():
    payments = {}
    if not os.path.exists(CSV_FILE):
        return payments
    with open(CSV_FILE, mode="r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            payments[row["transaction_id"]] = {
                "amount": float(row["amount"]),
                "status": row["status"],
                "date": row["date"],
                "customer_reference": row.get("customer_reference", "")
            }
    return payments

def write_payments(payments):
    with open(CSV_FILE, mode="w", newline="") as f:
        fieldnames = ["transaction_id", "amount", "status", "date", "customer_reference"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for tid, data in payments.items():
            writer.writerow({
                "transaction_id": tid,
                "amount": data["amount"],
                "status": data["status"],
                "date": data["date"],
                "customer_reference": data.get("customer_reference", "")
            })

def get_transaction(transaction_id):
    payments = read_payments()
    return payments.get(transaction_id, None)

def get_payment_status(transaction_id):
    payment = get_transaction(transaction_id)
    if payment:
        return payment["status"]
    return None

# Check status of transaction '2000' and cancel if pending
def cancel_if_pending(transaction_id):
    payments = read_payments()
    payment = payments.get(transaction_id)
    if payment and payment["status"] == "Pending":
        payment["status"] = "Cancelled"
        write_payments(payments)
        return f"Transaction {transaction_id} was pending and is now cancelled."
    elif payment:
        return f"Transaction {transaction_id} is not pending (current status: {payment['status']})."
    else:
        return "Transaction not found."

def initiate_refund(transaction_id, amount):
    payments = read_payments()
    payment = payments.get(transaction_id)
    if not payment:
        return "Transaction not found"
    if payment["status"] != "Pending":
        return "Refund not allowed — payment already settled"
    payment["status"] = "Refund Initiated"
    write_payments(payments)
    return f"Refund of {amount} initiated for transaction {transaction_id}"

import random

def generate_unique_id(payments):
    while True:
        tid = str(random.randint(10**10, 10**11 - 1))
        if tid not in payments:
            return tid

def add_payment(amount, status="Pending", customer_reference=None):
    payments = read_payments()
    transaction_id = generate_unique_id(payments)
    payments[transaction_id] = {
        "amount": amount,
        "status": status,
        "date": datetime.now().date().isoformat(),
        "customer_reference": customer_reference or ""
    }
    write_payments(payments)
    return f"Payment of {amount} added with transaction ID {transaction_id}"

# Search payment by transaction ID or customer reference
def search_payment(query):
    payments = read_payments()
    # Search by transaction ID
    if query in payments:
        return {query: payments[query]}
    # Search by customer reference
    result = {tid: data for tid, data in payments.items() if data.get("customer_reference", "") == query}
    return result

def change_payment_status(transaction_id, new_status):
    payments = read_payments()
    payment = payments.get(transaction_id)
    if not payment:
        return "Transaction not found"
    payment["status"] = new_status
    write_payments(payments)
    return f"Payment status for transaction {transaction_id} changed to {new_status}"

def delete_payment(transaction_id):
    payments = read_payments()
    if transaction_id not in payments:
        return "Transaction not found"
    del payments[transaction_id]
    write_payments(payments)
    return f"Payment with transaction ID {transaction_id} has been deleted"


