# db_utils.py
from datetime import datetime

# Fake payment database
payments = {
    "456789": {"amount": 200.0, "status": "Pending", "date": datetime.now()},
    "123456": {"amount": 500.0, "status": "Settled", "date": datetime.now()},
    "2000": {"amount": 2000.0, "status": "Pending", "date": datetime.now()},
}

def get_transaction(transaction_id):
    return payments.get(transaction_id, None)

def get_payment_status(transaction_id):
    payment = payments.get(transaction_id)
    if payment:
        return payment["status"]
    return None

# Check status of transaction '2000' and cancel if pending
def cancel_if_pending(transaction_id):
    payment = payments.get(transaction_id)
    if payment and payment["status"] == "Pending":
        payment["status"] = "Cancelled"
        return f"Transaction {transaction_id} was pending and is now cancelled."
    elif payment:
        return f"Transaction {transaction_id} is not pending (current status: {payment['status']})."
    else:
        return "Transaction not found."

def initiate_refund(transaction_id, amount):
    payment = payments.get(transaction_id)
    if not payment:
        return "Transaction not found"
    if payment["status"] != "Pending":
        return "Refund not allowed — payment already settled"
    payment["status"] = "Refund Initiated"
    return f"Refund of {amount} initiated for transaction {transaction_id}"

def add_payment(transaction_id, amount, status="Pending"):
    if transaction_id in payments:
        return "Transaction ID already exists"  
    payments[transaction_id] = {
        "amount": amount,
        "status": status,
        "date": datetime.now()
    }
    return f"Payment of {amount} added with transaction ID {transaction_id}"


def change_payment_status(transaction_id, new_status):
    payment = payments.get(transaction_id)
    if not payment:
        return "Transaction not found"
    payment["status"] = new_status
    return f"Payment status for transaction {transaction_id} changed to {new_status}"

def delete_payment(transaction_id):
    if transaction_id not in payments:
        return "Transaction not found" 
    del payments[transaction_id]
    return f"Payment with transaction ID {transaction_id} deleted"


