# payments_mcp

A simple Python module for managing and simulating payment transactions. This project provides basic utilities to add payments, check transaction status, initiate refunds, and cancel or delete transactions.

## Features

- Add new payments with custom transaction IDs and amounts
- Check the status of any transaction
- Initiate refunds for pending transactions
- Cancel or delete transactions based on their status
- Simulated in-memory database for demonstration and testing

## Usage

1. Clone the repository:
   ```sh
   git clone https://github.com/c0dewithad1tya/payments_mcp.git
   cd payments_mcp
   ```

2. Run or import the module in your Python project:
   ```python
   from db_utils import (
       add_payment,
       get_transaction,
       get_payment_status,
       initiate_refund,
       cancel_if_pending,
       delete_if_pending
   )

   # Example usage
   add_payment("2001", 1500.0)
   status = get_payment_status("2001")
   print(status)
   ```

## File Structure

- `db_utils.py` — Main module with payment management functions
- `server.py` — (Optional) Server logic for integrating with APIs or other services
- `requirements.txt` — List of dependencies (if any)

## Contributing

Feel free to fork, submit issues, or open pull requests to improve functionality or add new features.

## License

MIT License (or specify your preferred license)
