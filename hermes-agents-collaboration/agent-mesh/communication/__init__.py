"""
Communication module for Agent Mesh
Defines the message format and communication protocols between agents.
"""

from .messages import (
    Message,
    MessageType,
    MessagePriority,
    MessageQueue,
    create_task_request,
    create_knowledge_query,
    create_heartbeat
)
from .protocols import (
    Protocol,
    ProtocolState,
    ProtocolType,
    TaskDelegationProtocol,
    KnowledgeSharingProtocol,
    ProtocolManager
)

__all__ = [
    "Message",
    "MessageType",
    "MessagePriority",
    "MessageQueue",
    "create_task_request",
    "create_knowledge_query",
    "create_heartbeat",
    "Protocol",
    "ProtocolState",
    "ProtocolType",
    "TaskDelegationProtocol",
    "KnowledgeSharingProtocol",
    "ProtocolManager"
]
