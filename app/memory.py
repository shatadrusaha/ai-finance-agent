"""Conversation memory management - saves and loads message history."""
import json
from pathlib import Path
from typing import Any

from langchain.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
    ToolMessage,
)


class ConversationMemory:
    """Manages persistent conversation history stored as JSON.
    
    Loads and saves LangChain message histories to JSON files,
    enabling conversations to persist across sessions.
    """

    def __init__(self, conversation_id: str = "default"):
        """Initialize the conversation memory manager.

        Parameters
        ----------
        conversation_id : str, optional
            Unique identifier for this conversation thread.
            Used as the filename for storing history, by default "default".
        """
        self.conversation_id = conversation_id
        self.data_dir = Path("data/conversations")
        self.filepath = self.data_dir / f"{conversation_id}.json"
        
        # Create data directory if it doesn't exist
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def load_messages(self) -> list[AIMessage | HumanMessage | SystemMessage | ToolMessage]:
        """Load conversation message history from persistent storage.

        Reads JSON file containing all previous messages in this conversation.
        Returns empty list if no history exists yet.

        Returns
        -------
        list[BaseMessage]
            List of BaseMessage objects from the previous conversation,
            or empty list if no history found.
        """
        if not self.filepath.exists():
            return []
        
        try:
            with open(self.filepath, "r") as f:
                data = json.load(f)
            
            messages = []
            for msg_dict in data.get("messages", []):
                messages.append(self._deserialize_message(msg_dict))
            
            return messages
        except Exception as e:
            print(f"⚠️ Error loading messages: {e}")
            return []

    def save_messages(self, messages: list[AIMessage | HumanMessage | SystemMessage | ToolMessage]) -> None:
        """Save conversation message history to persistent storage.

        Serializes all messages to JSON and writes to file.
        Creates parent directories if they don't exist.

        Parameters
        ----------
        messages : list[BaseMessage]
            List of BaseMessage objects to persist.
        """
        try:
            data = {
                "conversation_id": self.conversation_id,
                "messages": [self._serialize_message(msg) for msg in messages],
            }
            
            with open(self.filepath, "w") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"⚠️ Error saving messages: {e}")

    def clear(self) -> None:
        """Clear all conversation history for this session.

        Deletes the JSON file containing the conversation history.
        """
        if self.filepath.exists():
            self.filepath.unlink()
            print("✓ Cleared conversation history")

    @staticmethod
    def _serialize_message(msg: AIMessage | HumanMessage | SystemMessage | ToolMessage) -> dict[str, Any]:
        """Convert a LangChain message object to a JSON-serializable dict.

        Parameters
        ----------
        msg : BaseMessage
            LangChain message object (HumanMessage, AIMessage, etc.)

        Returns
        -------
        dict[str, Any]
            Dictionary with 'type', 'content', and optional 'tool_call_id'.
        """
        return {
            "type": type(msg).__name__,
            "content": msg.content,
            "tool_call_id": getattr(msg, "tool_call_id", None),
        }

    @staticmethod
    def _deserialize_message(msg_dict: dict[str, Any]) -> AIMessage | HumanMessage | SystemMessage | ToolMessage:
        """Convert a JSON dictionary back to a LangChain message object.

        Parameters
        ----------
        msg_dict : dict[str, Any]
            Dictionary with 'type', 'content', and optional 'tool_call_id' keys.

        Returns
        -------
        BaseMessage
            Appropriate LangChain message object (HumanMessage, AIMessage, etc.).
            Defaults to HumanMessage if type is unrecognised.
        """
        msg_type = msg_dict.get("type")
        content = msg_dict.get("content", "")
        
        if msg_type == "HumanMessage":
            return HumanMessage(content=content)
        elif msg_type == "AIMessage":
            return AIMessage(content=content)
        elif msg_type == "ToolMessage":
            return ToolMessage(
                content=content,
                tool_call_id=msg_dict.get("tool_call_id"),
            )
        elif msg_type == "SystemMessage":
            return SystemMessage(content=content)
        else:
            # Default to HumanMessage if type is unknown
            return HumanMessage(content=content)
