# Sample change with money-handling mistakes, for the review skill to find.
# This is example input, not part of the plugin.


def total_price(items):
    # Mistake: money kept as a float. Cents drift over many items.
    total = 0.0
    for item in items:
        total += float(item["price"])
    return round(total, 2)


def handle_webhook(request):
    # Mistake: no signature check, and not safe to run twice.
    event = request.json
    fulfill_order(event["order_id"])
    return "ok"


def fulfill_order(order_id):
    pass
