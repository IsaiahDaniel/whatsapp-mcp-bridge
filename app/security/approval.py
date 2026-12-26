def requires_approval(action: str) -> bool:
    return action in {"send_message", "leave_group", "delete_message"}
