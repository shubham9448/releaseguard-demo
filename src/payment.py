# ReleaseGuard demonstration only
# Related GitHub issue: #1

processed_payments = {}


def process_payment(order_id, amount, idempotency_key):

    if idempotency_key in processed_payments:
        return processed_payments[idempotency_key]

    payment = {
        "order_id": order_id,
        "amount": amount,
        "status": "success"
    }

    processed_payments[idempotency_key] = payment

    return payment
