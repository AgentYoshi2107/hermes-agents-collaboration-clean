"""
Communication Protocol for Agent Mesh
Defines the message format and communication protocols between agents.
"""

import json
import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional
from enum import Enum


class MessageType(Enum):
    """Types of messages that can be exchanged between agents."""

    # Task-related messages
    TASK_REQUEST = "task_request"
    TASK_RESPONSE = "task_response"
    TASK_UPDATE = "task_update"
    TASK_COMPLETE = "task_complete"
    TASK_FAILED = "task_failed"

    # Knowledge-related messages
    KNOWLEDGE_QUERY = "knowledge_query"
    KNOWLEDGE_RESPONSE = "knowledge_response"
    KNOWLEDGE_UPDATE = "knowledge_update"

    # Coordination messages
    COORDINATION_REQUEST = "coordination_request"
    COORDINATION_RESPONSE = "coordination_response"
    COORDINATION_UPDATE = "coordination_update"

    # System messages
    HEARTBEAT = "heartbeat"
    STATUS = "status"
    ERROR = "error"


class MessagePriority(Enum):
    """Priority levels for messages."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class Message:
    """
    Structured message format for inter-agent communication.
    """

    def __init__(
        self,
        message_type: MessageType,
        sender: str,
        recipient: str,
        content: Dict[str, Any],
        priority: MessagePriority = MessagePriority.MEDIUM,
        correlation_id: Optional[str] = None,
        reply_to: Optional[str] = None
    ):
        """
        Initialize a message.

        Args:
            message_type: Type of the message
            sender: ID of the sender agent
            recipient: ID of the recipient agent
            content: Message content (dictionary)
            priority: Priority level
            correlation_id: ID for correlating related messages
            reply_to: ID of the message this is replying to
        """
        self.id = str(uuid.uuid4())
        self.message_type = message_type
        self.sender = sender
        self.recipient = recipient
        self.content = content
        self.priority = priority
        self.correlation_id = correlation_id or str(uuid.uuid4())
        self.reply_to = reply_to
        self.timestamp = datetime.now().isoformat()
        self.status = "pending"

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert message to dictionary.

        Returns:
            Dictionary representation of the message
        """
        return {
            "id": self.id,
            "type": self.message_type.value,
            "sender": self.sender,
            "recipient": self.recipient,
            "content": self.content,
            "priority": self.priority.value,
            "correlation_id": self.correlation_id,
            "reply_to": self.reply_to,
            "timestamp": self.timestamp,
            "status": self.status
        }

    def to_json(self) -> str:
        """
        Convert message to JSON string.

        Returns:
            JSON string representation of the message
        """
        return json.dumps(self.to_dict(), indent=2)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Message':
        """
        Create message from dictionary.

        Args:
            data: Dictionary representation of the message

        Returns:
            Message instance
        """
        message = cls(
            message_type=MessageType(data["type"]),
            sender=data["sender"],
            recipient=data["recipient"],
            content=data["content"],
            priority=MessagePriority(data["priority"]),
            correlation_id=data["correlation_id"],
            reply_to=data["reply_to"]
        )
        message.id = data["id"]
        message.timestamp = data["timestamp"]
        message.status = data["status"]
        return message

    @classmethod
    def from_json(cls, json_str: str) -> 'Message':
        """
        Create message from JSON string.

        Args:
            json_str: JSON string representation of the message

        Returns:
            Message instance
        """
        data = json.loads(json_str)
        return cls.from_dict(data)

    def reply(self, content: Dict[str, Any], message_type: Optional[MessageType] = None) -> 'Message':
        """
        Create a reply to this message.

        Args:
            content: Reply content
            message_type: Type of the reply message (defaults to response type)

        Returns:
            New message as a reply
        """
        if message_type is None:
            # Determine response type based on original message type
            if self.message_type == MessageType.TASK_REQUEST:
                message_type = MessageType.TASK_RESPONSE
            elif self.message_type == MessageType.KNOWLEDGE_QUERY:
                message_type = MessageType.KNOWLEDGE_RESPONSE
            elif self.message_type == MessageType.COORDINATION_REQUEST:
                message_type = MessageType.COORDINATION_RESPONSE
            else:
                message_type = MessageType.STATUS

        return Message(
            message_type=message_type,
            sender=self.recipient,
            recipient=self.sender,
            content=content,
            priority=self.priority,
            correlation_id=self.correlation_id,
            reply_to=self.id
        )

    def __repr__(self) -> str:
        """String representation of the message."""
        return f"Message(id={self.id[:8]}, type={self.message_type.value}, sender={self.sender}, recipient={self.recipient})"


class MessageQueue:
    """
    Queue for managing messages between agents.
    """

    def __init__(self):
        """Initialize the message queue."""
        self.messages: List[Message] = []
        self.pending: Dict[str, Message] = {}
        self.completed: Dict[str, Message] = {}

    def enqueue(self, message: Message) -> None:
        """
        Add a message to the queue.

        Args:
            message: Message to add
        """
        self.messages.append(message)
        self.pending[message.id] = message

    def dequeue(self, recipient: Optional[str] = None) -> Optional[Message]:
        """
        Get the next message from the queue.

        Args:
            recipient: Optional recipient filter

        Returns:
            Next message or None if queue is empty
        """
        if not self.messages:
            return None

        if recipient:
            # Find first message for the specified recipient
            for i, message in enumerate(self.messages):
                if message.recipient == recipient:
                    return self.messages.pop(i)
            return None
        else:
            # Return first message
            return self.messages.pop(0)

    def get_by_id(self, message_id: str) -> Optional[Message]:
        """
        Get a message by its ID.

        Args:
            message_id: ID of the message

        Returns:
            Message or None if not found
        """
        return self.pending.get(message_id) or self.completed.get(message_id)

    def mark_complete(self, message_id: str) -> None:
        """
        Mark a message as completed.

        Args:
            message_id: ID of the message
        """
        if message_id in self.pending:
            message = self.pending.pop(message_id)
            message.status = "completed"
            self.completed[message_id] = message

    def mark_failed(self, message_id: str, error: str) -> None:
        """
        Mark a message as failed.

        Args:
            message_id: ID of the message
            error: Error message
        """
        if message_id in self.pending:
            message = self.pending.pop(message_id)
            message.status = "failed"
            message.content["error"] = error
            self.completed[message_id] = message

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about the message queue.

        Returns:
            Dictionary with statistics
        """
        return {
            "total_messages": len(self.messages) + len(self.pending) + len(self.completed),
            "queued": len(self.messages),
            "pending": len(self.pending),
            "completed": len(self.completed)
        }


def create_task_request(
    sender: str,
    recipient: str,
    task_type: str,
    task_data: Dict[str, Any],
    priority: MessagePriority = MessagePriority.MEDIUM
) -> Message:
    """
    Create a task request message.

    Args:
        sender: ID of the sender agent
        recipient: ID of the recipient agent
        task_type: Type of task
        task_data: Task data
        priority: Priority level

    Returns:
        Task request message
    """
    return Message(
        message_type=MessageType.TASK_REQUEST,
        sender=sender,
        recipient=recipient,
        content={
            "task_type": task_type,
            "task_data": task_data
        },
        priority=priority
    )


def create_knowledge_query(
    sender: str,
    recipient: str,
    query: str,
    filters: Optional[Dict[str, Any]] = None,
    priority: MessagePriority = MessagePriority.MEDIUM
) -> Message:
    """
    Create a knowledge query message.

    Args:
        sender: ID of the sender agent
        recipient: ID of the recipient agent
        query: Query string
        filters: Optional filters
        priority: Priority level

    Returns:
        Knowledge query message
    """
    return Message(
        message_type=MessageType.KNOWLEDGE_QUERY,
        sender=sender,
        recipient=recipient,
        content={
            "query": query,
            "filters": filters or {}
        },
        priority=priority
    )


def create_heartbeat(sender: str, status: str) -> Message:
    """
    Create a heartbeat message.

    Args:
        sender: ID of the sender agent
        status: Status of the agent

    Returns:
        Heartbeat message
    """
    return Message(
        message_type=MessageType.HEARTBEAT,
        sender=sender,
        recipient="orchestrator",
        content={
            "status": status,
            "timestamp": datetime.now().isoformat()
        },
        priority=MessagePriority.LOW
    )


if __name__ == "__main__":
    # Test the message system
    print("🧪 Testing Agent Mesh Communication Protocol\n")

    # Create a task request
    task_request = create_task_request(
        sender="orchestrator",
        recipient="research_agent",
        task_type="research",
        task_data={
            "query": "Latest AI developments",
            "depth": "deep"
        },
        priority=MessagePriority.HIGH
    )

    print("📨 Task Request:")
    print(task_request.to_json())

    # Create a reply
    task_response = task_request.reply({
        "status": "completed",
        "results": ["AI development 1", "AI development 2"]
    })

    print("\n📩 Task Response:")
    print(task_response.to_json())

    # Test message queue
    print("\n📬 Testing Message Queue:")
    queue = MessageQueue()
    queue.enqueue(task_request)
    queue.enqueue(task_response)

    print(f"Queue stats: {queue.get_stats()}")

    # Dequeue a message
    message = queue.dequeue(recipient="research_agent")
    print(f"Dequeued message: {message}")

    print("\n✅ Communication protocol test completed!")
