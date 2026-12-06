# Basic Budget CLI

A Python command-line app that logs deposits, withdrawals, and purchases in SQLite and shows your current balance.

## The Problem

I wanted a simple way to keep track of what I spend and how much I have left. I built a local transaction log that that keeps all your transactions in one place.

## How It Works

The CLI menu in `src/app.py` lets you record a deposit, withdrawal, or purchase. You enter the amount in cents and can add an optional memo. The helpers in `src/db.py` save each transaction in `main.db`, and SQLite adds a timestamp and ID automatically. You can view your transaction history or check your balance, which is deposits minus withdrawals and purchases.

![System diagram](system_diagram.png)

## Tech Stack

- **Language** — Python 3.10 or newer
- **Libraries** — Built in `sqlite3` and `datetime`
- **Tools** — Git for cloning the code (and a terminal)
- **Storage** — A local SQLite database file `main.db`

## Setup and Usage

1. Install Git and Python 3.10 or newer. Python includes the libraries this project uses, so there are no packages to install with `pip`.
2. Clone the repository and open its root directory in your terminal.

    ```sh
    git clone https://github.com/LukasCanter/basic-budget-cli.git
    cd basic-budget-cli
    ```

3. Run the CLI. It creates `main.db` in the src folder on the first run (if you `cd src`).

    ```sh
    cd src
    python3 app.py
    ```

### Example

On a fresh database, choose `1` to deposit $50.00, `3` to log a $12.50 purchase, and `4` to see the remaining balance. Press Enter after each action to return to the menu. Choose `5` to see your transaction history or `6` to exit.

```text
Choose an option: 1
Amount in cents: 5000
Memo (optional): Paycheck
Deposit added (+$50.00)

Choose an option: 3
Amount in cents: 1250
Memo (optional): Lunch
Purchase added (-$12.50)

Choose an option: 4
Total Balance (Deposits - (Withdrawals + Purchases)): $37.50
```

## Roadmap

- [x] Set up the Git repository and SQLite transaction table.
- [x] Write the database helpers and connect them to the CLI menu.
- [x] Add deposits, withdrawals, and purchases with optional memos.
- [x] Display the current balance and transaction history.
- [ ] Add support for multiple accounts or users.

## Demo

[Watch the video walkthrough](https://youtu.be/DJqvuyixk8s)
