def format_health_bar(health: float, max_health: float, width: int = 20) -> str:
    if max_health <= 0:
        return "§cERROR"

    filled = int((health / max_health) * width)
    empty = width - filled
    return f"§c{'❤' * filled}§7{'🖤' * empty}"