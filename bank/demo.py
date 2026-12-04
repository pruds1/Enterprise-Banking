from bank.ledger import Ledger

def main():
    book = Ledger()
    book.post("e1", "opening", "cash", "acct-ada", 1000)
    book.transfer("e2", "acct-ada", "acct-bea", 250)
    print("ada", book.balance("acct-ada"))
    print("bea", book.balance("acct-bea"))

if __name__ == "__main__":
    main()
