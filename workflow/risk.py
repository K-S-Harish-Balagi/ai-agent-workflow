def assess_risk(request_type, data):

    amount = data.get("amount")

    try:
        amount = int(str(amount).replace(",", ""))
    except:
        amount = 0

    if amount > 50000:
        return {
            "priority": "High",
            "reason": "High refund amount"
        }

    if amount > 10000:
        return {
            "priority": "Medium",
            "reason": "Moderate refund amount"
        }

    return {
        "priority": "Low",
        "reason": "Normal request"
    }