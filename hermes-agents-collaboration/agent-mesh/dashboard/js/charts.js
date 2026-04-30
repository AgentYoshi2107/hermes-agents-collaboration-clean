// ===== CHARTS =====
// Crée et gère les graphiques du dashboard

let agentStatusChart = null;
let taskProgressChart = null;
let knowledgeChart = null;
let performanceChart = null;

// Fonction pour créer le graphique de statut des agents
function createAgentStatusChart(data) {
    const ctx = document.getElementById('agentStatusChart').getContext('2d');

    if (agentStatusChart) {
        agentStatusChart.destroy();
    }

    agentStatusChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['En ligne', 'Occupé', 'Hors ligne'],
            datasets: [{
                data: [data.online, data.busy, data.offline],
                backgroundColor: [
                    '#28a745',
                    '#ffc107',
                    '#dc3545'
                ],
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

// Fonction pour créer le graphique de progression des tâches
function createTaskProgressChart(data) {
    const ctx = document.getElementById('taskProgressChart').getContext('2d');

    if (taskProgressChart) {
        taskProgressChart.destroy();
    }

    taskProgressChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Complétées', 'En cours', 'En attente'],
            datasets: [{
                label: 'Tâches',
                data: [data.completed, data.running, data.pending],
                backgroundColor: [
                    '#28a745',
                    '#ffc107',
                    '#6c757d'
                ],
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        stepSize: 1
                    }
                }
            }
        }
    });
}

// Fonction pour créer le graphique de distribution des connaissances
function createKnowledgeChart(data) {
    const ctx = document.getElementById('knowledgeChart').getContext('2d');

    if (knowledgeChart) {
        knowledgeChart.destroy();
    }

    const labels = Object.keys(data);
    const values = Object.values(data);

    knowledgeChart = new Chart(ctx, {
        type: 'pie',
        data: {
            labels: labels,
            datasets: [{
                data: values,
                backgroundColor: [
                    '#667eea',
                    '#764ba2',
                    '#f093fb',
                    '#f5576c',
                    '#4facfe'
                ],
                borderWidth: 2,
                borderColor: '#fff'
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            }
        }
    });
}

// Fonction pour créer le graphique de performance des agents
function createPerformanceChart(data) {
    const ctx = document.getElementById('performanceChart').getContext('2d');

    if (performanceChart) {
        performanceChart.destroy();
    }

    const names = data.map(d => d.name);
    const successRates = data.map(d => d.success_rate);
    const executionTimes = data.map(d => d.avg_execution_time);

    performanceChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: names,
            datasets: [
                {
                    label: 'Taux de succès (%)',
                    data: successRates,
                    backgroundColor: '#667eea',
                    yAxisID: 'y'
                },
                {
                    label: 'Temps moyen (s)',
                    data: executionTimes,
                    backgroundColor: '#764ba2',
                    yAxisID: 'y1'
                }
            ]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'bottom'
                }
            },
            scales: {
                y: {
                    type: 'linear',
                    display: true,
                    position: 'left',
                    beginAtZero: true,
                    max: 100,
                    title: {
                        display: true,
                        text: 'Taux de succès (%)'
                    }
                },
                y1: {
                    type: 'linear',
                    display: true,
                    position: 'right',
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: 'Temps moyen (s)'
                    },
                    grid: {
                        drawOnChartArea: false
                    }
                }
            }
        }
    });
}

// Fonction pour mettre à jour tous les graphiques
function updateCharts(stats) {
    createAgentStatusChart(stats.agentStatus);
    createTaskProgressChart(stats.taskProgress);
    createKnowledgeChart(stats.knowledgeDistribution);
    createPerformanceChart(stats.agentPerformance);
}

// Fonction pour détruire tous les graphiques
function destroyCharts() {
    if (agentStatusChart) agentStatusChart.destroy();
    if (taskProgressChart) taskProgressChart.destroy();
    if (knowledgeChart) knowledgeChart.destroy();
    if (performanceChart) performanceChart.destroy();
}
