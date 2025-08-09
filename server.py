# server.py
from mcp.server.fastmcp import FastMCP
from db_utils import get_transaction, get_payment_status, initiate_refund

# Initialize the MCP server with FastMCP
mcp = FastMCP(name="payments-mcp")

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

if __name__ == "__main__":
    mcp.run()  # This starts the server (e.g., over stdio or HTTP)
