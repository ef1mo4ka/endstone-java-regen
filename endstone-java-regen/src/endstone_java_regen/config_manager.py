import json
from pathlib import Path
from typing import Any, Dict


class ConfigManager:
    def __init__(self, plugin):
        self.plugin = plugin
        self.config_path = Path(plugin.data_folder) / "config.json"
        self.config: Dict[str, Any] = {}

    def load(self):
        default = {"debug": False}

        if self.config_path.exists():
            try:
                with open(self.config_path, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    default.update(loaded)
                self.plugin.logger.info("§a[JavaRegen] Конфиг загружен")
            except Exception as e:
                self.plugin.logger.error(f"§c[JavaRegen] Ошибка: {e}")

        self.config = default
        self.save()

    def save(self):
        try:
            self.config_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self.config_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=4, ensure_ascii=False)
        except Exception as e:
            self.plugin.logger.error(f"§c[JavaRegen] Ошибка сохранения: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        return self.config.get(key, default)