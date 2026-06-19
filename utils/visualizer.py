import matplotlib.pyplot as plt

def create_chart(primary, secondary, oop):

    labels = ["Primary", "Secondary", "Patient"]
    values = [primary, secondary, oop]

    plt.figure(figsize=(6,4))
    plt.bar(labels, values)

    plt.title("Insurance Cost Flow")

    plt.savefig("outputs/cost_flow.png")
    plt.close()