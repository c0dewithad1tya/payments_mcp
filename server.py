# server.py

from mcp.server.fastmcp import FastMCP
from db_utils import get_transaction, get_payment_status, initiate_refund, add_payment, search_payment, read_payments, change_payment_status, delete_payment

# Initialize the MCP server with FastMCP
mcp = FastMCP(name="payments-mcp")


@mcp.tool()
def addPayment(amount: float, status: str = "Pending", customerReference: str = None):
    result = add_payment(amount, status, customerReference)
    return {"message": result}

@mcp.tool()
def searchPayment(query: str):
    result = search_payment(query)
    if not result:
        return {"error": "No payment found for query"}
    return result

@mcp.tool()
def getTransaction(transactionId: str):
    transaction = get_transaction(transactionId)
    if not transaction:
        return {"error": "Transaction not found"}
    return {"transactionId": transactionId, **transaction}

@mcp.tool()
def getPaymentStatus(transactionId: str):
    status = get_payment_status(transactionId)
    if not status:
        return {"error": "Transaction not found"}
    return {"transactionId": transactionId, "status": status}

@mcp.tool()
def initiateRefund(transactionId: str, amount: float):
    result = initiate_refund(transactionId, amount)
    return {"transactionId": transactionId, "message": result}

@mcp.tool()
def listPayments():
    payments = read_payments()
    return payments

@mcp.tool()
def changePaymentStatus(transactionId: str, newStatus: str):
    result = change_payment_status(transactionId, newStatus)
    return {"transactionId": transactionId, "message": result}

@mcp.tool()
def deletePayment(transactionId: str):
    result = delete_payment(transactionId)
    return {"transactionId": transactionId, "message": result}


if __name__ == "__main__":
    mcp.run()  # This starts the server (e.g., over stdio or HTTP)
