from endstone.plugin import Plugin
from .regen_loop import RegenLoop


class JavaRegen(Plugin):
    api_version = "0.11"

    def on_enable(self):
        self.logger.info("§a[JavaRegen] Плагин включён (регенерация зависит от голода)")

        # Отключаем ванильную регенерацию
        try:
            self.server.dispatch_command(self.server.command_sender, "gamerule naturalRegeneration false")
        except:
            pass

        self.regen_loop = RegenLoop(self)
        self.task = self.server.scheduler.run_task(self, self.regen_loop.run, 0, 1)

    def on_disable(self):
        if self.task:
            self.task.cancel()