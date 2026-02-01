from database import create_table
from gui import FinanceApp

def main():
    # vytvorenie databázy a tabuľky (ak ešte neexistuje)
    create_table()

    # spustenie GUI aplikácie
    app = FinanceApp()
    app.mainloop()

if __name__ == "__main__":
    main()