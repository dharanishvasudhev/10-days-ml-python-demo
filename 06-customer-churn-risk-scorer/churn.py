"""Rule-weighted logistic churn probability estimator."""
import math

def sigmoid(x):
    return 1.0 / (1.0 + math.exp(-x))

def churn_probability(tenure_months, monthly_charges, support_tickets):
    z = -1.2 - 0.08 * tenure_months + 0.025 * monthly_charges + 0.65 * support_tickets
    return sigmoid(z)

if __name__ == '__main__':
    customers = [
        ('C001', 2, 85, 4),
        ('C002', 24, 55, 0),
        ('C003', 6, 70, 2),
    ]
    for cid, tenure, charges, tickets in customers:
        prob = churn_probability(tenure, charges, tickets)
        print(f'{cid}: churn risk = {prob * 100:.1f}%')
