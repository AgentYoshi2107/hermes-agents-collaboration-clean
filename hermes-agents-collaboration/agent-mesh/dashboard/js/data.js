// ===== DATA LOADER =====
// Charge les données du système Agent Mesh

const agentMeshData = {
    agents: [],
    tasks: [],
    knowledge: [],
    events: []
};

// Fonction pour simuler le chargement des données
async function loadAgentMeshData() {
    try {
        // Simuler un appel API
        await new Promise(resolve => setTimeout(resolve, 500));

        // Données de démonstration
        agentMeshData.agents = [
            {
                id: "research_agent",
                name: "Research Agent",
                status: "online",
                capabilities: ["research", "analysis"],
                tasks_completed: 15,
                tasks_failed: 0,
                success_rate: 100.0,
                avg_execution_time: 2.5
            },
            {
                id: "synthesis_agent",
                name: "Synthesis Agent",
                status: "online",
                capabilities: ["synthesis", "writing"],
                tasks_completed: 10,
                tasks_failed: 1,
                success_rate: 90.9,
                avg_execution_time: 3.2
            },
            {
                id: "analysis_agent",
                name: "Analysis Agent",
                status: "busy",
                capabilities: ["analysis", "validation"],
                tasks_completed: 8,
                tasks_failed: 0,
                success_rate: 100.0,
                avg_execution_time: 1.8
            }
        ];

        agentMeshData.tasks = [
            {
                id: "task_1",
                type: "research",
                status: "completed",
                assigned_agent: "research_agent",
                priority: "high",
                created_at: "2026-04-30T08:00:00",
                completed_at: "2026-04-30T08:02:30"
            },
            {
                id: "task_2",
                type: "synthesis",
                status: "completed",
                assigned_agent: "synthesis_agent",
                priority: "medium",
                created_at: "2026-04-30T08:03:00",
                completed_at: "2026-04-30T08:06:12"
            },
            {
                id: "task_3",
                type: "analysis",
                status: "running",
                assigned_agent: "analysis_agent",
                priority: "high",
                created_at: "2026-04-30T08:07:00",
                completed_at: null
            }
        ];

        agentMeshData.knowledge = [
            {
                id: "mem_0",
                content: "Python is a great programming language for data science",
                category: "programming",
                agent_id: "research_agent",
                created_at: "2026-04-30T08:00:00"
            },
            {
                id: "mem_1",
                content: "Machine learning requires large datasets for training",
                category: "ai",
                agent_id: "research_agent",
                created_at: "2026-04-30T08:01:00"
            },
            {
                id: "mem_2",
                content: "FastEmbed provides fast embeddings for semantic search",
                category: "tools",
                agent_id: "synthesis_agent",
                created_at: "2026-04-30T08:02:00"
            }
        ];

        agentMeshData.events = [
            {
                timestamp: "2026-04-30T08:00:00",
                type: "agent_registered",
                agent_id: "research_agent",
                task_id: null,
                details: "Agent registered"
            },
            {
                timestamp: "2026-04-30T08:00:05",
                type: "task_created",
                agent_id: "orchestrator",
                task_id: "task_1",
                details: "Task created"
            },
            {
                timestamp: "2026-04-30T08:00:10",
                type: "task_started",
                agent_id: "research_agent",
                task_id: "task_1",
                details: "Task started"
            },
            {
                timestamp: "2026-04-30T08:02:30",
                type: "task_completed",
                agent_id: "research_agent",
                task_id: "task_1",
                details: "Task completed successfully"
            },
            {
                timestamp: "2026-04-30T08:03:00",
                type: "task_created",
                agent_id: "orchestrator",
                task_id: "task_2",
                details: "Task created"
            },
            {
                timestamp: "2026-04-30T08:03:05",
                type: "task_started",
                agent_id: "synthesis_agent",
                task_id: "task_2",
                details: "Task started"
            },
            {
                timestamp: "2026-04-30T08:06:12",
                type: "task_completed",
                agent_id: "synthesis_agent",
                task_id: "task_2",
                details: "Task completed successfully"
            },
            {
                timestamp: "2026-04-30T08:07:00",
                type: "task_created",
                agent_id: "orchestrator",
                task_id: "task_3",
                details: "Task created"
            },
            {
                timestamp: "2026-04-30T08:07:05",
                type: "task_started",
                agent_id: "analysis_agent",
                task_id: "task_3",
                details: "Task started"
            }
        ];

        console.log('✅ Données Agent Mesh chargées avec succès');
        return agentMeshData;
    } catch (error) {
        console.error('❌ Erreur lors du chargement des données:', error);
        return agentMeshData;
    }
}

// Fonction pour obtenir les statistiques
function getStats() {
    const agents = agentMeshData.agents;
    const tasks = agentMeshData.tasks;
    const knowledge = agentMeshData.knowledge;

    return {
        activeAgents: agents.filter(a => a.status === 'online' || a.status === 'busy').length,
        activeTasks: tasks.filter(t => t.status === 'running').length,
        completedTasks: tasks.filter(t => t.status === 'completed').length,
        totalKnowledge: knowledge.length,
        agentStatus: {
            online: agents.filter(a => a.status === 'online').length,
            busy: agents.filter(a => a.status === 'busy').length,
            offline: agents.filter(a => a.status === 'offline').length
        },
        taskProgress: {
            completed: tasks.filter(t => t.status === 'completed').length,
            running: tasks.filter(t => t.status === 'running').length,
            pending: tasks.filter(t => t.status === 'pending').length
        },
        knowledgeDistribution: knowledge.reduce((acc, k) => {
            acc[k.category] = (acc[k.category] || 0) + 1;
            return acc;
        }, {}),
        agentPerformance: agents.map(a => ({
            name: a.name,
            tasks_completed: a.tasks_completed,
            success_rate: a.success_rate,
            avg_execution_time: a.avg_execution_time
        }))
    };
}

// Fonction pour formater le timestamp
function formatTimestamp(timestamp) {
    const date = new Date(timestamp);
    return date.toLocaleString('fr-FR');
}

// Fonction pour obtenir le type d'événement en français
function getEventType(type) {
    const types = {
        'agent_registered': 'Agent enregistré',
        'task_created': 'Tâche créée',
        'task_started': 'Tâche démarrée',
        'task_completed': 'Tâche complétée',
        'task_failed': 'Tâche échouée',
        'knowledge_added': 'Connaissance ajoutée',
        'knowledge_queried': 'Connaissance recherchée'
    };
    return types[type] || type;
}
