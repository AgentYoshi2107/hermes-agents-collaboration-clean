"""
Test script for Agent Mesh Orchestrator
Tests the complete orchestrator functionality.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from orchestrator import Orchestrator, Monitor
from communication import Message, MessageType, MessagePriority


def test_orchestrator():
    """Test the orchestrator functionality."""
    print("🧪 Testing Agent Mesh Orchestrator\n")
    print("=" * 60)

    # Create orchestrator and monitor
    orchestrator = Orchestrator()
    monitor = Monitor()

    # Register agents
    print("\n📝 Registering agents...")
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

    monitor.register_agent("research_agent", {"name": "Research Agent"})
    monitor.register_agent("synthesis_agent", {"name": "Synthesis Agent"})

    print("✅ Registered 2 agents")

    # Create tasks
    print("\n📋 Creating tasks...")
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

    task3 = orchestrator.create_task(
        task_type="analysis",
        data={"data": "sample data"},
        priority="low"
    )

    print(f"✅ Created 3 tasks: {task1.id}, {task2.id}, {task3.id}")

    # Process tasks
    print("\n🚀 Processing tasks...")
    dispatched = orchestrator.process_tasks()

    print(f"✅ Dispatched {len(dispatched)} tasks:")
    for d in dispatched:
        print(f"  - {d['task_id']} -> {d['agent_id']} ({d['task_type']})")

        # Start monitoring
        monitor.start_task(d['task_id'], d['agent_id'])

    # Complete first task
    print("\n✅ Completing first task...")
    orchestrator.complete_task(task1.id, {"results": ["AI development 1", "AI development 2"]})
    monitor.complete_task(task1.id, {"results": ["AI development 1", "AI development 2"]})

    # Process remaining tasks
    print("\n🚀 Processing remaining tasks...")
    dispatched = orchestrator.process_tasks()

    print(f"✅ Dispatched {len(dispatched)} tasks:")
    for d in dispatched:
        print(f"  - {d['task_id']} -> {d['agent_id']} ({d['task_type']})")

        # Start monitoring
        monitor.start_task(d['task_id'], d['agent_id'])

    # Complete remaining tasks
    print("\n✅ Completing remaining tasks...")
    orchestrator.complete_task(task2.id, {"synthesis": "Synthesized content"})
    monitor.complete_task(task2.id, {"synthesis": "Synthesized content"})

    orchestrator.complete_task(task3.id, {"analysis": "Analysis result"})
    monitor.complete_task(task3.id, {"analysis": "Analysis result"})

    # Get stats
    print("\n📊 Orchestrator Stats:")
    print("=" * 60)
    stats = orchestrator.get_stats()
    print(f"Tasks:")
    print(f"  Total: {stats['tasks']['total_tasks']}")
    print(f"  Pending: {stats['tasks']['pending_tasks']}")
    print(f"  Completed: {stats['tasks']['completed_tasks']}")
    print(f"  Failed: {stats['tasks']['failed_tasks']}")

    print(f"\nAgents:")
    print(f"  Total: {stats['agents']['total_agents']}")
    print(f"  Available: {stats['agents']['available_agents']}")
    print(f"  Status distribution: {stats['agents']['status_distribution']}")

    print(f"\nActive tasks: {stats['active_tasks']}")

    # Get monitor stats
    print("\n📊 Monitor Stats:")
    print("=" * 60)
    monitor_stats = monitor.get_stats()
    print(f"Agents:")
    print(f"  Total: {monitor_stats['agents']['total']}")
    print(f"  Online: {monitor_stats['agents']['online']}")
    print(f"  Busy: {monitor_stats['agents']['busy']}")
    print(f"  Offline: {monitor_stats['agents']['offline']}")

    print(f"\nTasks:")
    print(f"  Total: {monitor_stats['tasks']['total_tasks']}")
    print(f"  Completed: {monitor_stats['tasks']['completed_tasks']}")
    print(f"  Failed: {monitor_stats['tasks']['failed_tasks']}")
    print(f"  Avg execution time: {monitor_stats['tasks']['avg_execution_time']:.2f}s")

    print(f"\nEvents: {monitor_stats['events']}")

    # Get agent performance
    print("\n🎯 Agent Performance:")
    print("=" * 60)
    for agent_id in ["research_agent", "synthesis_agent"]:
        perf = monitor.get_agent_performance(agent_id)
        if perf:
            print(f"{agent_id}:")
            print(f"  Total tasks: {perf['total_tasks']}")
            print(f"  Completed: {perf['tasks_completed']}")
            print(f"  Failed: {perf['tasks_failed']}")
            print(f"  Success rate: {perf['success_rate']}%")
            print(f"  Avg execution time: {perf['avg_execution_time']}s")

    # Test message creation
    print("\n📨 Testing Message Creation:")
    print("=" * 60)

    message = Message(
        message_type=MessageType.TASK_REQUEST,
        sender="orchestrator",
        recipient="research_agent",
        content={
            "task_type": "research",
            "task_data": {"query": "Test query"}
        },
        priority=MessagePriority.HIGH
    )

    print("Created message:")
    print(message.to_json())

    # Test message reply
    reply = message.reply({
        "status": "completed",
        "results": ["result1", "result2"]
    })

    print("\nReply message:")
    print(reply.to_json())

    print("\n" + "=" * 60)
    print("✅ All tests completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    test_orchestrator()
