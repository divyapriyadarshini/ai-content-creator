"""
Conversation Memory — stores past interactions so agents can
adapt tone/style based on follow-up requests.
"""
from typing import List, Dict


class ConversationMemory:
    def __init__(self, max_turns: int = 10):
        self.max_turns = max_turns
        self._history: List[Dict[str, str]] = []
        self.last_content: str = ""
        self.last_topic: str = ""
        self.last_format: str = ""
        self.last_tone: str = ""

    def add(self, role: str, content: str) -> None:
        self._history.append({"role": role, "content": content})
        if len(self._history) > self.max_turns * 2:
            self._history = self._history[-(self.max_turns * 2):]

    def get_messages(self) -> List[Dict[str, str]]:
        return self._history.copy()

    def get_context_summary(self) -> str:
        if not self.last_topic:
            return "No previous content generated."
        return (
            f"Previously generated: {self.last_format} about '{self.last_topic}' "
            f"in a '{self.last_tone}' tone."
        )

    def update_last(self, topic: str, fmt: str, tone: str, content: str) -> None:
        self.last_topic = topic
        self.last_format = fmt
        self.last_tone = tone
        self.last_content = content

    def clear(self) -> None:
        self._history.clear()
        self.last_content = ""
        self.last_topic = ""
        self.last_format = ""
        self.last_tone = ""

    def has_history(self) -> bool:
        return bool(self._history)