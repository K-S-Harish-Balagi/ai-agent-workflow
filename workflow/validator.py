def validate_request(request_type, data):

    required_fields = []

    if request_type == "Refund Request":
        required_fields = [
            "invoice_id",
            "amount",
            "payment_reference",
            "email"
        ]

    missing = []

    for field in required_fields:
        if not data.get(field):
            missing.append(field)

    if missing:
        return {
            "status": "Incomplete",
            "missing_fields": missing
        }

    return {
        "status": "Complete",
        "missing_fields": []
    }