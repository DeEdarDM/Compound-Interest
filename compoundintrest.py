import matplotlib.pyplot as plt

def compound_interest_with_deposits():
    print("=== Compound Interest Calculator with Monthly Deposits ===")

    P = float(input("Enter the initial principal amount: "))
    r = float(input("Enter the annual interest rate (in %): ")) / 100
    n = 12  # Compounded monthly
    t = int(input("Enter the time (in years): "))
    PMT = float(input("Enter the monthly deposit amount: "))

    years = list(range(1, t+1))
    amounts = []

    for year in years:
        # Amount from initial principal
        A = P * (1 + r/n) ** (n*year)
        # Amount from monthly deposits
        A += PMT * (((1 + r/n) ** (n*year) - 1) / (r/n))
        amounts.append(A)

    CI = amounts[-1] - (P + PMT * 12 * t)

    print(f"\nFinal Amount after {t} years: {amounts[-1]:.2f}")
    print(f"Compound Interest earned: {CI:.2f}")

    # 📊 Plot graph
    plt.plot(years, amounts, marker="o", linestyle="--", color="green")
    plt.title("Compound Interest with Monthly Deposits")
    plt.xlabel("Years")
    plt.ylabel("Total Amount")
    plt.grid(True)
    plt.show()


# Run program
compound_interest_with_deposits()
