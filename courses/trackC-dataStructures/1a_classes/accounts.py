"""C1a: your own kinds of objects: accounts that lock themselves.

An Account remembers its name and its wrong passwords. After too many wrong ones in a row, it locks.
An AccountList holds many accounts.

    ada = Account("ada")        # 3 wrong passwords are allowed, unless you say something else
    ada.wrong_password()
    print(ada.failed)           # 1
    print(ada.locked)           # False

Try it:  py accounts.py
"""


class Account:
    """One user account. Its four values: name, limit, failed (wrong passwords in a row) and locked (True or False)."""

    def __init__(self, name: str, limit: int = 3) -> None:
        """A new account has no wrong passwords, and it isn't locked."""
        self.name = name
        self.limit = limit
        self.failed = 0
        self.locked = False

    def wrong_password(self) -> None:
        """Count one wrong password. When failed reaches the limit, lock the account.
        A locked account stays as it is: nothing is counted any more."""
        if self.locked:
            return
        self.failed += 1
        if self.failed >= self.limit:
            self.locked = True

    def right_password(self) -> bool:
        """Not locked: start counting from 0 again, and return True. Locked: change nothing, and return False."""
        if self.locked:
            return False
        self.failed = 0
        return True

    def unlock(self) -> None:
        """The help desk opens the account again: not locked, and no wrong passwords."""
        self.locked = False
        self.failed = 0


class AccountList:
    """Many accounts, in the order in which they were added."""

    def __init__(self) -> None:
        self.accounts = []

    def add(self, account: Account) -> None:
        self.accounts.append(account)

    def __len__(self) -> int:
        """How many accounts? This makes len(...) work."""
        return len(self.accounts)

    def find(self, name: str) -> Account | None:
        """Return the Account with this name (the object itself), or None if there is none."""
        for account in self.accounts:
            if account.name == name:
                return account
        return None

    def locked_names(self) -> list[str]:
        """Return a list with the names of all locked accounts, in the order in which they were added."""
        return [account.name for account in self.accounts if account.locked]


if __name__ == "__main__":
    team = AccountList()
    for name in ["ada", "ben", "cleo"]:
        team.add(Account(name))
    ben = team.find("ben")
    for _ in range(3):
        ben.wrong_password()
    print(len(team), "accounts, locked:", team.locked_names())   # 3 accounts, locked: ['ben']
    print("ben's right password:", ben.right_password())         # False: the account is locked
    ben.unlock()
    print("and after unlock:", ben.right_password())             # True
