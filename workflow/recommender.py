def recommend_action(request_type, validation, priority):

    if validation["status"] == "Incomplete":
        return "Request additional information from customer"

    if request_type == "Refund Request":
        return "Forward to Finance Refund Team"

    if request_type == "Technical Problem":
        return "Assign to Technical Support"

    if request_type == "Contract Review":
        return "Send to Legal Team"

    return "Send to Operations Team"