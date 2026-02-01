import matplotlib.pyplot as plt

def show_expense_chart(data):
    if not data:
        return

    plt.figure()
    plt.pie(data.values(), labels=data.keys(), autopct="%1.1f%%")
    plt.title("Výdavky podľa kategórií")
    plt.show()