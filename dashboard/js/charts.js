// ===== CHARTS CONFIGURATION =====
// Configuration et création des graphiques avec Chart.js

let performanceChart, radarChart, timeChart, operationsChart;

// Couleurs pour les frameworks
const frameworkColors = {
    mem0: {
        primary: 'rgba(74, 158, 255, 0.8)',
        secondary: 'rgba(74, 158, 255, 0.2)',
        border: 'rgba(74, 158, 255, 1)'
    },
    letta: {
        primary: 'rgba(155, 89, 182, 0.8)',
        secondary: 'rgba(155, 89, 182, 0.2)',
        border: 'rgba(155, 89, 182, 1)'
    },
    openviking: {
        primary: 'rgba(46, 204, 113, 0.8)',
        secondary: 'rgba(46, 204, 113, 0.2)',
        border: 'rgba(46, 204, 113, 1)'
    },
    cognee: {
        primary: 'rgba(230, 126, 34, 0.8)',
        secondary: 'rgba(230, 126, 34, 0.2)',
        border: 'rgba(230, 126, 34, 1)'
    }
};

// Configuration globale de Chart.js
Chart.defaults.color = '#a0a0b0';
Chart.defaults.borderColor = '#3a3a5c';
Chart.defaults.font.family = "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif";

// Créer le graphique de performance (barres)
function createPerformanceChart(data) {
    const ctx = document.getElementById('performanceChart').getContext('2d');
    const frameworks = Object.values(data);

    const datasets = frameworks.map(fw => ({
        label: fw.displayName,
        data: [
            fw.total_writes,
            fw.total_reads,
            fw.total_errors,
            (fw.avg_write_time * 1e6).toFixed(2),
            (fw.avg_read_time * 1e6).toFixed(2)
        ],
        backgroundColor: frameworkColors[fw.name].primary,
        borderColor: frameworkColors[fw.name].border,
        borderWidth: 2
    }));

    performanceChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Écritures', 'Lectures', 'Erreurs', 'Temps Écriture (μs)', 'Temps Lecture (μs)'],
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'top',
                    labels: {
                        color: '#ffffff',
                        font: {
                            size: 12
                        }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(15, 15, 26, 0.9)',
                    titleColor: '#ffffff',
                    bodyColor: '#a0a0b0',
                    borderColor: '#4a9eff',
                    borderWidth: 1
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    grid: {
                        color: 'rgba(58, 58, 92, 0.5)'
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// Créer le graphique radar (multidimensionnel)
function createRadarChart(data) {
    const ctx = document.getElementById('radarChart').getContext('2d');
    const frameworks = Object.values(data);

    // Normaliser les données pour le radar chart
    const maxWrites = Math.max(...frameworks.map(fw => fw.total_writes));
    const maxReads = Math.max(...frameworks.map(fw => fw.total_reads));
    const maxWriteTime = Math.max(...frameworks.map(fw => fw.avg_write_time));
    const maxReadTime = Math.max(...frameworks.map(fw => fw.avg_read_time));

    const datasets = frameworks.map(fw => {
        // Inverser les temps (plus c'est petit, mieux c'est)
        const writeSpeed = 1 - (fw.avg_write_time / maxWriteTime);
        const readSpeed = 1 - (fw.avg_read_time / maxReadTime);
        const errorRate = 1 - (fw.total_errors / (fw.total_writes + fw.total_reads || 1));
        const volume = (fw.total_writes + fw.total_reads) / (maxWrites + maxReads);

        return {
            label: fw.displayName,
            data: [
                writeSpeed * 100,
                readSpeed * 100,
                errorRate * 100,
                volume * 100,
                (writeSpeed + readSpeed) / 2 * 100
            ],
            backgroundColor: frameworkColors[fw.name].secondary,
            borderColor: frameworkColors[fw.name].border,
            borderWidth: 2,
            pointBackgroundColor: frameworkColors[fw.name].primary,
            pointBorderColor: '#fff',
            pointHoverBackgroundColor: '#fff',
            pointHoverBorderColor: frameworkColors[fw.name].primary
        };
    });

    radarChart = new Chart(ctx, {
        type: 'radar',
        data: {
            labels: ['Vitesse Écriture', 'Vitesse Lecture', 'Fiabilité', 'Volume', 'Performance Globale'],
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'top',
                    labels: {
                        color: '#ffffff',
                        font: {
                            size: 12
                        }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(15, 15, 26, 0.9)',
                    titleColor: '#ffffff',
                    bodyColor: '#a0a0b0',
                    borderColor: '#4a9eff',
                    borderWidth: 1
                }
            },
            scales: {
                r: {
                    beginAtZero: true,
                    max: 100,
                    grid: {
                        color: 'rgba(58, 58, 92, 0.5)'
                    },
                    angleLines: {
                        color: 'rgba(58, 58, 92, 0.5)'
                    },
                    pointLabels: {
                        color: '#ffffff',
                        font: {
                            size: 11
                        }
                    }
                }
            }
        }
    });
}

// Créer le graphique de temps (lignes)
function createTimeChart(data) {
    const ctx = document.getElementById('timeChart').getContext('2d');
    const frameworks = Object.values(data);

    const datasets = frameworks.map(fw => ({
        label: fw.displayName,
        data: [
            { x: 'Écriture Min', y: fw.min_write_time * 1e6 },
            { x: 'Écriture Avg', y: fw.avg_write_time * 1e6 },
            { x: 'Écriture P95', y: fw.p95_write_time * 1e6 },
            { x: 'Lecture Min', y: fw.min_read_time * 1e6 },
            { x: 'Lecture Avg', y: fw.avg_read_time * 1e6 },
            { x: 'Lecture P95', y: fw.p95_read_time * 1e6 }
        ],
        borderColor: frameworkColors[fw.name].border,
        backgroundColor: frameworkColors[fw.name].secondary,
        borderWidth: 2,
        tension: 0.4,
        fill: true
    }));

    timeChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['Écriture Min', 'Écriture Avg', 'Écriture P95', 'Lecture Min', 'Lecture Avg', 'Lecture P95'],
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'top',
                    labels: {
                        color: '#ffffff',
                        font: {
                            size: 12
                        }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(15, 15, 26, 0.9)',
                    titleColor: '#ffffff',
                    bodyColor: '#a0a0b0',
                    borderColor: '#4a9eff',
                    borderWidth: 1,
                    callbacks: {
                        label: function(context) {
                            return `${context.dataset.label}: ${context.parsed.y.toFixed(2)} μs`;
                        }
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: 'Temps (microsecondes)',
                        color: '#a0a0b0'
                    },
                    grid: {
                        color: 'rgba(58, 58, 92, 0.5)'
                    }
                },
                x: {
                    grid: {
                        display: false
                    }
                }
            }
        }
    });
}

// Créer le graphique de distribution des opérations (doughnut)
function createOperationsChart(data) {
    const ctx = document.getElementById('operationsChart').getContext('2d');
    const frameworks = Object.values(data);

    const writeData = frameworks.map(fw => fw.total_writes);
    const readData = frameworks.map(fw => fw.total_reads);

    operationsChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: frameworks.map(fw => `${fw.displayName} (Écriture)`),
            datasets: [{
                data: writeData,
                backgroundColor: frameworks.map(fw => frameworkColors[fw.name].primary),
                borderColor: frameworks.map(fw => frameworkColors[fw.name].border),
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'right',
                    labels: {
                        color: '#ffffff',
                        font: {
                            size: 11
                        },
                        padding: 15
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(15, 15, 26, 0.9)',
                    titleColor: '#ffffff',
                    bodyColor: '#a0a0b0',
                    borderColor: '#4a9eff',
                    borderWidth: 1
                }
            }
        }
    });
}

// Mettre à jour tous les graphiques
function updateAllCharts(data) {
    // Détruire les graphiques existants
    if (performanceChart) performanceChart.destroy();
    if (radarChart) radarChart.destroy();
    if (timeChart) timeChart.destroy();
    if (operationsChart) operationsChart.destroy();

    // Recréer les graphiques avec les nouvelles données
    createPerformanceChart(data);
    createRadarChart(data);
    createTimeChart(data);
    createOperationsChart(data);
}

// Initialisation des graphiques
document.addEventListener('DOMContentLoaded', async () => {
    await loadBenchmarkData();
    updateAllCharts(benchmarkData);
});
