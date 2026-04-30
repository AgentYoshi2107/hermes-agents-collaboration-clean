"""
Monitor for Agent Mesh
Tracks and monitors agent and task execution.
"""

from typing import Dict, Any, List, Optional
from datetime import datetime, timedelta
import json


class AgentStatus:
    """
    Status of an agent.
    """

    def __init__(self, agent_id: str):
        """
        Initialize agent status.

        Args:
            agent_id: ID of the agent
        """
        self.agent_id = agent_id
        self.status = "offline"
        self.last_heartbeat: Optional[str] = None
        self.tasks_completed = 0
        self.tasks_failed = 0
        self.total_execution_time = 0.0
        self.current_task: Optional[str] = None
        self.metadata: Dict[str, Any] = {}

    def update_heartbeat(self) -> None:
        """Update the heartbeat timestamp."""
        self.last_heartbeat = datetime.now().isoformat()
        if self.status == "offline":
            self.status = "online"

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert to dictionary.

        Returns:
            Dictionary representation
        """
        return {
            "agent_id": self.agent_id,
            "status": self.status,
            "last_heartbeat": self.last_heartbeat,
            "tasks_completed": self.tasks_completed,
            "tasks_failed": self.tasks_failed,
            "total_execution_time": self.total_execution_time,
            "current_task": self.current_task,
            "metadata": self.metadata
        }


class TaskExecution:
    """
    Execution details of a task.
    """

    def __init__(self, task_id: str, agent_id: str):
        """
        Initialize task execution.

        Args:
            task_id: ID of the task
            agent_id: ID of the agent executing the task
        """
        self.task_id = task_id
        self.agent_id = agent_id
        self.started_at: Optional[str] = None
        self.completed_at: Optional[str] = None
        self.status = "pending"
        self.result: Optional[Any] = None
        self.error: Optional[str] = None
        self.execution_time: Optional[float] = None
        self.steps: List[Dict[str, Any]] = []

    def start(self) -> None:
        """Start the task execution."""
        self.started_at = datetime.now().isoformat()
        self.status = "running"
        self.add_step("started", {"timestamp": self.started_at})

    def complete(self, result: Any) -> None:
        """
        Complete the task execution.

        Args:
            result: Task result
        """
        self.completed_at = datetime.now().isoformat()
        self.status = "completed"
        self.result = result

        if self.started_at:
            start = datetime.fromisoformat(self.started_at)
            end = datetime.fromisoformat(self.completed_at)
            self.execution_time = (end - start).total_seconds()

        self.add_step("completed", {
            "timestamp": self.completed_at,
            "execution_time": self.execution_time
        })

    def fail(self, error: str) -> None:
        """
        Fail the task execution.

        Args:
            error: Error message
        """
        self.completed_at = datetime.now().isoformat()
        self.status = "failed"
        self.error = error

        if self.started_at:
            start = datetime.fromisoformat(self.started_at)
            end = datetime.fromisoformat(self.completed_at)
            self.execution_time = (end - start).total_seconds()

        self.add_step("failed", {
            "timestamp": self.completed_at,
            "error": error,
            "execution_time": self.execution_time
        })

    def add_step(self, step_type: str, data: Dict[str, Any]) -> None:
        """
        Add a step to the execution.

        Args:
            step_type: Type of step
            data: Step data
        """
        self.steps.append({
            "type": step_type,
            "data": data,
            "timestamp": datetime.now().isoformat()
        })

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert to dictionary.

        Returns:
            Dictionary representation
        """
        return {
            "task_id": self.task_id,
            "agent_id": self.agent_id,
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "status": self.status,
            "result": self.result,
            "error": self.error,
            "execution_time": self.execution_time,
            "steps": self.steps
        }


class Monitor:
    """
    Monitor for tracking agent and task execution.
    """

    def __init__(self):
        """Initialize the monitor."""
        self.agent_statuses: Dict[str, AgentStatus] = {}
        self.task_executions: Dict[str, TaskExecution] = {}
        self.events: List[Dict[str, Any]] = []
        self.metrics: Dict[str, Any] = {
            "total_tasks": 0,
            "completed_tasks": 0,
            "failed_tasks": 0,
            "total_execution_time": 0.0,
            "avg_execution_time": 0.0
        }

    def register_agent(self, agent_id: str, metadata: Optional[Dict[str, Any]] = None) -> None:
        """
        Register an agent for monitoring.

        Args:
            agent_id: ID of the agent
            metadata: Optional metadata
        """
        if agent_id not in self.agent_statuses:
            self.agent_statuses[agent_id] = AgentStatus(agent_id)
            if metadata:
                self.agent_statuses[agent_id].metadata = metadata

            self.log_event("agent_registered", {"agent_id": agent_id})

    def update_heartbeat(self, agent_id: str) -> None:
        """
        Update agent heartbeat.

        Args:
            agent_id: ID of the agent
        """
        if agent_id in self.agent_statuses:
            self.agent_statuses[agent_id].update_heartbeat()

    def start_task(self, task_id: str, agent_id: str) -> None:
        """
        Start monitoring a task.

        Args:
            task_id: ID of the task
            agent_id: ID of the agent executing the task
        """
        execution = TaskExecution(task_id, agent_id)
        execution.start()
        self.task_executions[task_id] = execution

        if agent_id in self.agent_statuses:
            self.agent_statuses[agent_id].current_task = task_id
            self.agent_statuses[agent_id].status = "busy"

        self.metrics["total_tasks"] += 1
        self.log_event("task_started", {"task_id": task_id, "agent_id": agent_id})

    def complete_task(self, task_id: str, result: Any) -> None:
        """
        Complete a task.

        Args:
            task_id: ID of the task
            result: Task result
        """
        if task_id in self.task_executions:
            execution = self.task_executions[task_id]
            execution.complete(result)

            agent_id = execution.agent_id
            if agent_id in self.agent_statuses:
                self.agent_statuses[agent_id].tasks_completed += 1
                self.agent_statuses[agent_id].total_execution_time += execution.execution_time or 0
                self.agent_statuses[agent_id].current_task = None
                self.agent_statuses[agent_id].status = "online"

            self.metrics["completed_tasks"] += 1
            self.metrics["total_execution_time"] += execution.execution_time or 0
            self._update_avg_execution_time()

            self.log_event("task_completed", {
                "task_id": task_id,
                "agent_id": agent_id,
                "execution_time": execution.execution_time
            })

    def fail_task(self, task_id: str, error: str) -> None:
        """
        Fail a task.

        Args:
            task_id: ID of the task
            error: Error message
        """
        if task_id in self.task_executions:
            execution = self.task_executions[task_id]
            execution.fail(error)

            agent_id = execution.agent_id
            if agent_id in self.agent_statuses:
                self.agent_statuses[agent_id].tasks_failed += 1
                self.agent_statuses[agent_id].current_task = None
                self.agent_statuses[agent_id].status = "online"

            self.metrics["failed_tasks"] += 1
            self._update_avg_execution_time()

            self.log_event("task_failed", {
                "task_id": task_id,
                "agent_id": agent_id,
                "error": error
            })

    def get_agent_status(self, agent_id: str) -> Optional[AgentStatus]:
        """
        Get agent status.

        Args:
            agent_id: ID of the agent

        Returns:
            Agent status or None if not found
        """
        return self.agent_statuses.get(agent_id)

    def get_task_execution(self, task_id: str) -> Optional[TaskExecution]:
        """
        Get task execution.

        Args:
            task_id: ID of the task

        Returns:
            Task execution or None if not found
        """
        return self.task_executions.get(task_id)

    def get_all_agent_statuses(self) -> List[AgentStatus]:
        """
        Get all agent statuses.

        Returns:
            List of agent statuses
        """
        return list(self.agent_statuses.values())

    def get_all_task_executions(self) -> List[TaskExecution]:
        """
        Get all task executions.

        Returns:
            List of task executions
        """
        return list(self.task_executions.values())

    def get_events(
        self,
        limit: Optional[int] = None,
        agent_id: Optional[str] = None,
        task_id: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Get events.

        Args:
            limit: Optional limit on number of events
            agent_id: Optional agent ID filter
            task_id: Optional task ID filter

        Returns:
            List of events
        """
        events = self.events

        if agent_id:
            events = [e for e in events if e.get("agent_id") == agent_id]

        if task_id:
            events = [e for e in events if e.get("task_id") == task_id]

        if limit:
            events = events[-limit:]

        return events

    def log_event(self, event_type: str, data: Dict[str, Any]) -> None:
        """
        Log an event.

        Args:
            event_type: Type of event
            data: Event data
        """
        event = {
            "type": event_type,
            "data": data,
            "timestamp": datetime.now().isoformat()
        }
        self.events.append(event)

    def _update_avg_execution_time(self) -> None:
        """Update average execution time."""
        completed = self.metrics["completed_tasks"]
        total_time = self.metrics["total_execution_time"]

        if completed > 0:
            self.metrics["avg_execution_time"] = total_time / completed

    def get_stats(self) -> Dict[str, Any]:
        """
        Get statistics.

        Returns:
            Dictionary with statistics
        """
        return {
            "agents": {
                "total": len(self.agent_statuses),
                "online": sum(1 for s in self.agent_statuses.values() if s.status == "online"),
                "busy": sum(1 for s in self.agent_statuses.values() if s.status == "busy"),
                "offline": sum(1 for s in self.agent_statuses.values() if s.status == "offline")
            },
            "tasks": self.metrics.copy(),
            "events": len(self.events)
        }

    def get_agent_performance(self, agent_id: str) -> Optional[Dict[str, Any]]:
        """
        Get agent performance metrics.

        Args:
            agent_id: ID of the agent

        Returns:
            Dictionary with performance metrics or None if not found
        """
        status = self.agent_statuses.get(agent_id)
        if not status:
            return None

        total_tasks = status.tasks_completed + status.tasks_failed
        success_rate = (status.tasks_completed / total_tasks * 100) if total_tasks > 0 else 0
        avg_time = (status.total_execution_time / status.tasks_completed) if status.tasks_completed > 0 else 0

        return {
            "agent_id": agent_id,
            "total_tasks": total_tasks,
            "tasks_completed": status.tasks_completed,
            "tasks_failed": status.tasks_failed,
            "success_rate": round(success_rate, 2),
            "avg_execution_time": round(avg_time, 2),
            "total_execution_time": round(status.total_execution_time, 2)
        }


if __name__ == "__main__":
    # Test the monitor
    print("🧪 Testing Agent Mesh Monitor\n")

    # Create monitor
    monitor = Monitor()

    # Register agents
    monitor.register_agent("research_agent", {"name": "Research Agent", "version": "1.0"})
    monitor.register_agent("synthesis_agent", {"name": "Synthesis Agent", "version": "1.0"})

    # Update heartbeats
    monitor.update_heartbeat("research_agent")
    monitor.update_heartbeat("synthesis_agent")

    # Start tasks
    monitor.start_task("task_1", "research_agent")
    monitor.start_task("task_2", "synthesis_agent")

    # Complete tasks
    monitor.complete_task("task_1", {"results": ["result1", "result2"]})
    monitor.fail_task("task_2", "Network error")

    # Get stats
    print("📊 Monitor Stats:")
    print(json.dumps(monitor.get_stats(), indent=2))

    # Get agent performance
    print("\n🎯 Agent Performance:")
    for agent_id in ["research_agent", "synthesis_agent"]:
        perf = monitor.get_agent_performance(agent_id)
        if perf:
            print(f"  {agent_id}:")
            print(f"    Total tasks: {perf['total_tasks']}")
            print(f"    Success rate: {perf['success_rate']}%")
            print(f"    Avg execution time: {perf['avg_execution_time']}s")

    # Get events
    print("\n📋 Recent Events:")
    for event in monitor.get_events(limit=5):
        print(f"  [{event['timestamp']}] {event['type']}: {event['data']}")

    print("\n✅ Monitor test completed!")
