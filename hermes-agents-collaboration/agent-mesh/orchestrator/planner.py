"""
Orchestrator for Agent Mesh
Coordinates agents and manages task distribution.
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
import json


class Task:
    """
    Represents a task to be executed by an agent.
    """

    def __init__(
        self,
        task_id: str,
        task_type: str,
        data: Dict[str, Any],
        priority: str = "medium",
        dependencies: Optional[List[str]] = None
    ):
        """
        Initialize a task.

        Args:
            task_id: Unique task ID
            task_type: Type of task
            data: Task data
            priority: Task priority (low, medium, high, critical)
            dependencies: List of task IDs this task depends on
        """
        self.id = task_id
        self.type = task_type
        self.data = data
        self.priority = priority
        self.dependencies = dependencies or []
        self.status = "pending"
        self.assigned_agent: Optional[str] = None
        self.result: Optional[Any] = None
        self.error: Optional[str] = None
        self.created_at = datetime.now().isoformat()
        self.started_at: Optional[str] = None
        self.completed_at: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert task to dictionary.

        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self.id,
            "type": self.type,
            "data": self.data,
            "priority": self.priority,
            "dependencies": self.dependencies,
            "status": self.status,
            "assigned_agent": self.assigned_agent,
            "result": self.result,
            "error": self.error,
            "created_at": self.created_at,
            "started_at": self.started_at,
            "completed_at": self.completed_at
        }


class TaskPlanner:
    """
    Plans and organizes tasks for execution.
    """

    def __init__(self):
        """Initialize the task planner."""
        self.tasks: Dict[str, Task] = {}
        self.task_queue: List[str] = []
        self.completed_tasks: List[str] = []
        self.failed_tasks: List[str] = []

    def create_task(
        self,
        task_type: str,
        data: Dict[str, Any],
        priority: str = "medium",
        dependencies: Optional[List[str]] = None
    ) -> Task:
        """
        Create a new task.

        Args:
            task_type: Type of task
            data: Task data
            priority: Task priority
            dependencies: List of task IDs this task depends on

        Returns:
            Created task
        """
        import uuid
        task_id = f"task_{uuid.uuid4().hex[:8]}"

        task = Task(
            task_id=task_id,
            task_type=task_type,
            data=data,
            priority=priority,
            dependencies=dependencies
        )

        self.tasks[task_id] = task
        self.task_queue.append(task_id)

        return task

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by ID.

        Args:
            task_id: ID of the task

        Returns:
            Task or None if not found
        """
        return self.tasks.get(task_id)

    def get_ready_tasks(self) -> List[Task]:
        """
        Get tasks that are ready to be executed.

        Returns:
            List of ready tasks
        """
        ready_tasks = []

        for task_id in self.task_queue:
            task = self.tasks[task_id]

            # Check if task is pending
            if task.status != "pending":
                continue

            # Check if dependencies are satisfied
            dependencies_satisfied = all(
                dep_id in self.completed_tasks
                for dep_id in task.dependencies
            )

            if dependencies_satisfied:
                ready_tasks.append(task)

        # Sort by priority
        priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        ready_tasks.sort(key=lambda t: priority_order.get(t.priority, 2))

        return ready_tasks

    def mark_task_started(self, task_id: str, agent_id: str) -> None:
        """
        Mark a task as started.

        Args:
            task_id: ID of the task
            agent_id: ID of the agent executing the task
        """
        if task_id in self.tasks:
            task = self.tasks[task_id]
            task.status = "running"
            task.assigned_agent = agent_id
            task.started_at = datetime.now().isoformat()

    def mark_task_completed(self, task_id: str, result: Any) -> None:
        """
        Mark a task as completed.

        Args:
            task_id: ID of the task
            result: Task result
        """
        if task_id in self.tasks:
            task = self.tasks[task_id]
            task.status = "completed"
            task.result = result
            task.completed_at = datetime.now().isoformat()

            if task_id in self.task_queue:
                self.task_queue.remove(task_id)

            self.completed_tasks.append(task_id)

    def mark_task_failed(self, task_id: str, error: str) -> None:
        """
        Mark a task as failed.

        Args:
            task_id: ID of the task
            error: Error message
        """
        if task_id in self.tasks:
            task = self.tasks[task_id]
            task.status = "failed"
            task.error = error
            task.completed_at = datetime.now().isoformat()

            if task_id in self.task_queue:
                self.task_queue.remove(task_id)

            self.failed_tasks.append(task_id)

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about tasks.

        Returns:
            Dictionary with statistics
        """
        status_counts = {}
        for task in self.tasks.values():
            status = task.status
            status_counts[status] = status_counts.get(status, 0) + 1

        return {
            "total_tasks": len(self.tasks),
            "pending_tasks": len(self.task_queue),
            "completed_tasks": len(self.completed_tasks),
            "failed_tasks": len(self.failed_tasks),
            "status_distribution": status_counts
        }


class TaskDispatcher:
    """
    Dispatches tasks to available agents.
    """

    def __init__(self):
        """Initialize the task dispatcher."""
        self.agents: Dict[str, Dict[str, Any]] = {}
        self.agent_capabilities: Dict[str, List[str]] = {}
        self.agent_load: Dict[str, int] = {}

    def register_agent(
        self,
        agent_id: str,
        capabilities: List[str],
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """
        Register an agent.

        Args:
            agent_id: ID of the agent
            capabilities: List of capabilities the agent supports
            metadata: Optional metadata about the agent
        """
        self.agents[agent_id] = {
            "id": agent_id,
            "capabilities": capabilities,
            "metadata": metadata or {},
            "status": "available",
            "registered_at": datetime.now().isoformat()
        }
        self.agent_capabilities[agent_id] = capabilities
        self.agent_load[agent_id] = 0

    def unregister_agent(self, agent_id: str) -> None:
        """
        Unregister an agent.

        Args:
            agent_id: ID of the agent
        """
        if agent_id in self.agents:
            del self.agents[agent_id]
            del self.agent_capabilities[agent_id]
            del self.agent_load[agent_id]

    def get_available_agents(self, capability: Optional[str] = None) -> List[str]:
        """
        Get available agents.

        Args:
            capability: Optional capability filter

        Returns:
            List of available agent IDs
        """
        available = []

        for agent_id, agent_info in self.agents.items():
            if agent_info["status"] != "available":
                continue

            if capability and capability not in self.agent_capabilities[agent_id]:
                continue

            available.append(agent_id)

        # Sort by load (least loaded first)
        available.sort(key=lambda aid: self.agent_load.get(aid, 0))

        return available

    def dispatch_task(self, task: Task) -> Optional[str]:
        """
        Dispatch a task to an available agent.

        Args:
            task: Task to dispatch

        Returns:
            ID of the assigned agent or None if no agent available
        """
        # Get agents with the required capability
        available_agents = self.get_available_agents(capability=task.type)

        if not available_agents:
            return None

        # Assign to the least loaded agent
        agent_id = available_agents[0]
        self.agent_load[agent_id] += 1

        return agent_id

    def update_agent_status(self, agent_id: str, status: str) -> None:
        """
        Update agent status.

        Args:
            agent_id: ID of the agent
            status: New status (available, busy, offline)
        """
        if agent_id in self.agents:
            self.agents[agent_id]["status"] = status

    def task_completed(self, agent_id: str) -> None:
        """
        Mark a task as completed for an agent.

        Args:
            agent_id: ID of the agent
        """
        if agent_id in self.agent_load:
            self.agent_load[agent_id] = max(0, self.agent_load[agent_id] - 1)

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about agents.

        Returns:
            Dictionary with statistics
        """
        status_counts = {}
        for agent in self.agents.values():
            status = agent["status"]
            status_counts[status] = status_counts.get(status, 0) + 1

        return {
            "total_agents": len(self.agents),
            "available_agents": len(self.get_available_agents()),
            "status_distribution": status_counts,
            "agent_load": self.agent_load.copy()
        }


class Orchestrator:
    """
    Main orchestrator for coordinating agents and tasks.
    """

    def __init__(self):
        """Initialize the orchestrator."""
        self.planner = TaskPlanner()
        self.dispatcher = TaskDispatcher()
        self.active_tasks: Dict[str, str] = {}  # task_id -> agent_id

    def create_task(
        self,
        task_type: str,
        data: Dict[str, Any],
        priority: str = "medium",
        dependencies: Optional[List[str]] = None
    ) -> Task:
        """
        Create a new task.

        Args:
            task_type: Type of task
            data: Task data
            priority: Task priority
            dependencies: List of task IDs this task depends on

        Returns:
            Created task
        """
        return self.planner.create_task(task_type, data, priority, dependencies)

    def register_agent(
        self,
        agent_id: str,
        capabilities: List[str],
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """
        Register an agent.

        Args:
            agent_id: ID of the agent
            capabilities: List of capabilities
            metadata: Optional metadata
        """
        self.dispatcher.register_agent(agent_id, capabilities, metadata)

    def process_tasks(self) -> List[Dict[str, Any]]:
        """
        Process ready tasks and dispatch them to agents.

        Returns:
            List of dispatched tasks
        """
        ready_tasks = self.planner.get_ready_tasks()
        dispatched = []

        for task in ready_tasks:
            agent_id = self.dispatcher.dispatch_task(task)

            if agent_id:
                self.planner.mark_task_started(task.id, agent_id)
                self.active_tasks[task.id] = agent_id

                dispatched.append({
                    "task_id": task.id,
                    "agent_id": agent_id,
                    "task_type": task.type,
                    "priority": task.priority
                })

        return dispatched

    def complete_task(self, task_id: str, result: Any) -> None:
        """
        Complete a task.

        Args:
            task_id: ID of the task
            result: Task result
        """
        task = self.planner.get_task(task_id)
        if task and task.assigned_agent:
            self.planner.mark_task_completed(task_id, result)
            self.dispatcher.task_completed(task.assigned_agent)

            if task_id in self.active_tasks:
                del self.active_tasks[task_id]

    def fail_task(self, task_id: str, error: str) -> None:
        """
        Fail a task.

        Args:
            task_id: ID of the task
            error: Error message
        """
        task = self.planner.get_task(task_id)
        if task and task.assigned_agent:
            self.planner.mark_task_failed(task_id, error)
            self.dispatcher.task_completed(task.assigned_agent)

            if task_id in self.active_tasks:
                del self.active_tasks[task_id]

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics about the orchestrator.

        Returns:
            Dictionary with statistics
        """
        return {
            "tasks": self.planner.get_stats(),
            "agents": self.dispatcher.get_stats(),
            "active_tasks": len(self.active_tasks)
        }


if __name__ == "__main__":
    # Test the orchestrator
    print("🧪 Testing Agent Mesh Orchestrator\n")

    # Create orchestrator
    orchestrator = Orchestrator()

    # Register agents
    orchestrator.register_agent(
        agent_id="research_agent",
        capabilities=["research", "analysis"],
        metadata={"name": "Research Agent", "version": "1.0"}
    )

    orchestrator.register_agent(
        agent_id="synthesis_agent",
        capabilities=["synthesis", "writing"],
        metadata={"name": "Synthesis Agent", "version": "1.0"}
    )

    # Create tasks
    task1 = orchestrator.create_task(
        task_type="research",
        data={"query": "Latest AI developments"},
        priority="high"
    )

    task2 = orchestrator.create_task(
        task_type="synthesis",
        data={"sources": ["source1", "source2"]},
        priority="medium",
        dependencies=[task1.id]
    )

    print(f"📋 Created tasks: {task1.id}, {task2.id}")

    # Process tasks
    dispatched = orchestrator.process_tasks()
    print(f"\n🚀 Dispatched tasks:")
    for d in dispatched:
        print(f"  - {d['task_id']} -> {d['agent_id']}")

    # Complete task
    orchestrator.complete_task(task1.id, {"results": ["AI development 1", "AI development 2"]})

    # Process remaining tasks
    dispatched = orchestrator.process_tasks()
    print(f"\n🚀 Dispatched tasks (after completion):")
    for d in dispatched:
        print(f"  - {d['task_id']} -> {d['agent_id']}")

    # Get stats
    print(f"\n📊 Orchestrator Stats:")
    print(json.dumps(orchestrator.get_stats(), indent=2))

    print("\n✅ Orchestrator test completed!")
