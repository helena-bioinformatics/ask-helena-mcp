from dify_plugin import ToolProvider


class AskHelenaProvider(ToolProvider):
    def validate_credentials(self, credentials: dict) -> None:
        return None
