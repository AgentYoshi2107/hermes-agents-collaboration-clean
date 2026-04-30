"""
Communication Protocols for Agent Mesh
Defines the protocols and rules for inter-agent communication.
"""

from typing import Dict, Any, List, Optional, Callable
from enum import Enum
import time


class ProtocolState(Enum):
    """States of a communication protocol."""

    INITIATED = "initiated"
    NEGOTIATING = "negotiating"
    AGREED = "agreed"
    EXECUTING = "executing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class ProtocolType(Enum):
    """Types of communication protocols."""

    # Task delegation protocols
    TASK_DELEGATION = "task_delegation"
    TASK_DISTRIBUTION = "task_distribution"
    TASK_COORDINATION = "task_coordination"

    # Knowledge sharing protocols
    KNOWLEDGE_SHARING = "knowledge_sharing"
    KNOWLEDGE_SYNC = "knowledge_sync"
    KNOWLEDGE_QUERY = "knowledge_query"

    # Coordination protocols
    RESOURCE_ALLOCATION = "resource_allocation"
    CONFLICT_RESOLUTION = "conflict_resolution"
    CONSENSUS = "consensus"


class Protocol:
    """
    Base class for communication protocols.
    """

    def __init__(self, protocol_type: ProtocolType, participants: List[str]):
        """
        Initialize a protocol.

        Args:
            protocol_type: Type of protocol
            participants: List of participant agent IDs
        """
        self.id = f"{protocol_type.value}_{int(time.time())}"
        self.protocol_type = protocol_type
        self.participants = participants
        self.state = ProtocolState.INITIATED
        self.initiator = participants[0] if participants else None
        self.data: Dict[str, Any] = {}
        self.history: List[Dict[str, Any]] = []
        self.created_at = time.time()
        self.updated_at = time.time()

    def transition(self, new_state: ProtocolState) -> None:
        """
        Transition to a new state.

        Args:
            new_state: New state to transition to
        """
        self.history.append({
            "from_state": self.state.value,
            "to_state": new_state.value,
            "timestamp": time.time()
        })
        self.state = new_state
        self.updated_at = time.time()

    def add_data(self, key: str, value: Any) -> None:
        """
        Add data to the protocol.

        Args:
            key: Data key
            value: Data value
        """
        self.data[key] = value
        self.updated_at = time.time()

    def get_data(self, key: str, default: Any = None) -> Any:
        """
        Get data from the protocol.

        Args:
            key: Data key
            default: Default value if key not found

        Returns:
            Data value or default
        """
        return self.data.get(key, default)

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert protocol to dictionary.

        Returns:
            Dictionary representation of the protocol
        """
        return {
            "id": self.id,
            "type": self.protocol_type.value,
            "participants": self.participants,
            "state": self.state.value,
            "initiator": self.initiator,
            "data": self.data,
            "history": self.history,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }


class TaskDelegationProtocol(Protocol):
    """
    Protocol for delegating tasks between agents.
    """

    def __init__(self, delegator: str, delegatee: str, task: Dict[str, Any]):
        """
        Initialize a task delegation protocol.

        Args:
            delegator: ID of the delegating agent
            delegatee: ID of the delegated agent
            task: Task to delegate
        """
        super().__init__(ProtocolType.TASK_DELEGATION, [delegator, delegatee])
        self.delegator = delegator
        self.delegatee = delegatee
        self.task = task
        self.add_data("task", task)
        self.add_data("status", "pending")
        self.add_data("result", None)

    def propose(self) -> None:
        """Propose the task delegation."""
        self.transition(ProtocolState.NEGOTIATING)
        self.add_data("status", "proposed")

    def accept(self) -> None:
        """Accept the task delegation."""
        self.transition(ProtocolState.AGREED)
        self.add_data("status", "accepted")

    def reject(self, reason: str) -> None:
        """
        Reject the task delegation.

        Args:
            reason: Reason for rejection
        """
        self.transition(ProtocolState.FAILED)
        self.add_data("status", "rejected")
        self.add_data("rejection_reason", reason)

    def start_execution(self) -> None:
        """Start executing the task."""
        self.transition(ProtocolState.EXECUTING)
        self.add_data("status", "executing")

    def complete(self, result: Any) -> None:
        """
        Complete the task.

        Args:
            result: Task result
        """
        self.transition(ProtocolState.COMPLETED)
        self.add_data("status", "completed")
        self.add_data("result", result)

    def fail(self, error: str) -> None:
        """
        Fail the task.

        Args:
            error: Error message
        """
        self.transition(ProtocolState.FAILED)
        self.add_data("status", "failed")
        self.add_data("error", error)


class KnowledgeSharingProtocol(Protocol):
    """
    Protocol for sharing knowledge between agents.
    """

    def __init__(self, sharer: str, receiver: str, knowledge: Dict[str, Any]):
        """
        Initialize a knowledge sharing protocol.

        Args:
            sharer: ID of the sharing agent
            receiver: ID of the receiving agent
            knowledge: Knowledge to share
        """
        super().__init__(ProtocolType.KNOWLEDGE_SHARING, [sharer, receiver])
        self.sharer = sharer
        self.receiver = receiver
        self.knowledge = knowledge
        self.add_data("knowledge", knowledge)
        self.add_data("status", "pending")

    def offer(self) -> None:
        """Offer the knowledge."""
        self.transition(ProtocolState.NEGOTIATING)
        self.add_data("status", "offered")

    def accept(self) -> None:
        """Accept the knowledge."""
        self.transition(ProtocolState.AGREED)
        self.add_data("status", "accepted")

    def reject(self, reason: str) -> None:
        """
        Reject the knowledge.

        Args:
            reason: Reason for rejection
        """
        self.transition(ProtocolState.FAILED)
        self.add_data("status", "rejected")
        self.add_data("rejection_reason", reason)

    def share(self) -> None:
        """Share the knowledge."""
        self.transition(ProtocolState.EXECUTING)
        self.add_data("status", "sharing")

    def complete(self) -> None:
        """Complete the knowledge sharing."""
        self.transition(ProtocolState.COMPLETED)
        self.add_data("status", "completed")


class ProtocolManager:
    """
    Manager for communication protocols.
    """

    def __init__(self):
        """Initialize the protocol manager."""
        self.protocols: Dict[str, Protocol] = {}
        self.active_protocols: Dict[str, Protocol] = {}

    def create_protocol(
        self,
        protocol_type: ProtocolType,
        participants: List[str],
        **kwargs
    ) -> Protocol:
        """
        Create a new protocol.

        Args:
            protocol_type: Type of protocol
            participants: List of participant agent IDs
            **kwargs: Additional protocol-specific arguments

        Returns:
            Created protocol
        """
        if protocol_type == ProtocolType.TASK_DELEGATION:
            protocol = TaskDelegationProtocol(
                delegator=kwargs.get("delegator"),
                delegatee=kwargs.get("delegatee"),
                task=kwargs.get("task")
            )
        elif protocol_type == ProtocolType.KNOWLEDGE_SHARING:
            protocol = KnowledgeSharingProtocol(
                sharer=kwargs.get("sharer"),
                receiver=kwargs.get("receiver"),
                knowledge=kwargs.get("knowledge")
            )
        else:
            protocol = Protocol(protocol_type, participants)

        self.protocols[protocol.id] = protocol
        self.active_protocols[protocol.id] = protocol
        return protocol

    def get_protocol(self, protocol_id: str) -> Optional[Protocol]:
        """
        Get a protocol by ID.

        Args:
            protocol_id: ID of the protocol

        Returns:
            Protocol or None if not found
        """
        return self.protocols.get(protocol_id)

    def get_active_protocols(self, agent_id: Optional[str] = None) -> List[Protocol]:
        """
        Get active protocols.

        Args:
            agent_id: Optional agent ID filter

        Returns:
            List of active protocols
        """
        if agent_id:
            return [
                protocol for protocol in self.active_protocols.values()
                if agent_id in protocol.participants
            ]
        return list(self.active_protocols.values())

    def complete_protocol(self, protocol_id: str) -> None:
        """
        Mark a protocol as completed.

        Args:
            protocol_id: ID of the protocol
        """
        if protocol_id in self.active_protocols:
            protocol = self.active_protocols.pop(protocol_id)
            protocol.transition(ProtocolState.COMPLETED)

    def fail_protocol(self, protocol_id: str, error: str) -> None:
        """
        Mark a protocol as failed.

        Args:
            protocol_id: ID of the protocol
            error: Error message
        """
        if protocol_id in self.active_protocols:
            protocol = self.active_protocols.pop(protocol_id)
            protocol.transition(ProtocolState.FAILED)
            protocol.add_data("error", error)

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about protocols.

        Returns:
            Dictionary with statistics
        """
        state_counts = {}
        for protocol in self.protocols.values():
            state = protocol.state.value
            state_counts[state] = state_counts.get(state, 0) + 1

        return {
            "total_protocols": len(self.protocols),
            "active_protocols": len(self.active_protocols),
            "state_distribution": state_counts
        }


if __name__ == "__main__":
    # Test the protocol system
    print("🧪 Testing Agent Mesh Communication Protocols\n")

    # Create protocol manager
    manager = ProtocolManager()

    # Create a task delegation protocol
    task_protocol = manager.create_protocol(
        protocol_type=ProtocolType.TASK_DELEGATION,
        participants=["orchestrator", "research_agent"],
        delegator="orchestrator",
        delegatee="research_agent",
        task={
            "type": "research",
            "query": "Latest AI developments"
        }
    )

    print("📋 Task Delegation Protocol:")
    print(task_protocol.to_dict())

    # Simulate protocol flow
    task_protocol.propose()
    task_protocol.accept()
    task_protocol.start_execution()
    task_protocol.complete({"results": ["AI development 1", "AI development 2"]})

    print("\n✅ Protocol completed:")
    print(task_protocol.to_dict())

    # Get stats
    print(f"\n📊 Protocol Manager Stats:")
    print(manager.get_stats())

    print("\n✅ Communication protocols test completed!")
