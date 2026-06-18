class RegenLoop:
    def __init__(self, plugin):
        self.plugin = plugin
        self.regen_cooldown = {}

    def run(self):
        for player in self.plugin.server.online_players:
            if not player.is_valid:
                continue

            if "survival" not in str(player.game_mode).lower():
                continue

            health = player.health
            max_health = player.max_health
            hunger = player.hunger

            # Не регенерируем, если здоровье полное
            if health <= 0 or health >= max_health:
                continue

            # Регенерация ТОЛЬКО если голод >= 18 (как в ванилле)
            if hunger < 18:
                continue

            player_id = str(player.id)
            if player_id not in self.regen_cooldown:
                self.regen_cooldown[player_id] = 0

            # Регенерация 1 ХП / сек (20 тиков)
            self.regen_cooldown[player_id] += 1

            if self.regen_cooldown[player_id] >= 20:
                player.health = min(health + 1, max_health)
                self.regen_cooldown[player_id] = 0

                # Тратим голод (как в ванилле)
                new_hunger = max(0, hunger - 0.5)
                player.hunger = new_hunger