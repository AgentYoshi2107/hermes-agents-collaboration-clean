// ===== DATA LOADER =====
// Charge les données des benchmarks depuis les fichiers JSON

const benchmarkData = {
    mem0: null,
    letta: null,
    openviking: null,
    cognee: null,
    local: null
};

// Fonction pour charger les données JSON
async function loadBenchmarkData() {
    try {
        // Charger les données depuis les fichiers JSON
        const [mem0Data, lettaData, openvikingData, cogneeData, localData] = await Promise.all([
            fetch('data/mem0_metrics.json').then(res => res.json()),
            fetch('data/letta_metrics.json').then(res => res.json()),
            fetch('data/openviking_metrics.json').then(res => res.json()),
            fetch('data/cognee_metrics.json').then(res => res.json()),
            fetch('data/local_embeddings_metrics.json').then(res => res.json())
        ]);

        benchmarkData.mem0 = { ...mem0Data, name: 'mem0', displayName: 'mem0' };
        benchmarkData.letta = { ...lettaData, name: 'letta', displayName: 'letta' };
        benchmarkData.openviking = { ...openvikingData, name: 'openviking', displayName: 'OpenViking' };
        benchmarkData.cognee = { ...cogneeData, name: 'cognee', displayName: 'cognee' };
        benchmarkData.local = { ...localData, name: 'local', displayName: 'Local Embeddings' };

        console.log('✅ Données chargées avec succès');
        return benchmarkData;
    } catch (error) {
        console.error('❌ Erreur lors du chargement des données:', error);
        // Données de fallback si les fichiers ne sont pas disponibles
        return getFallbackData();
    }
}

// Données de fallback pour le développement
function getFallbackData() {
    return {
        mem0: {
            name: 'mem0',
            displayName: 'mem0',
            total_writes: 15,
            total_reads: 8,
            total_errors: 0,
            avg_write_time: 2.5590260823567706e-06,
            min_write_time: 1.430511474609375e-06,
            max_write_time: 1.0728836059570312e-05,
            p95_write_time: 1.0728836059570312e-05,
            avg_read_time: 2.2143125534057617e-05,
            min_read_time: 1.5497207641601562e-05,
            max_read_time: 3.0517578125e-05,
            p95_read_time: 3.0517578125e-05
        },
        letta: {
            name: 'letta',
            displayName: 'letta',
            total_writes: 15,
            total_reads: 8,
            total_errors: 0,
            avg_write_time: 2.3365020751953127e-06,
            min_write_time: 1.1920928955078125e-06,
            max_write_time: 9.775161743164062e-06,
            p95_write_time: 9.775161743164062e-06,
            avg_read_time: 2.22623348236084e-05,
            min_read_time: 1.5735626220703125e-05,
            max_read_time: 3.0517578125e-05,
            p95_read_time: 3.0517578125e-05
        },
        openviking: {
            name: 'openviking',
            displayName: 'OpenViking',
            total_writes: 15,
            total_reads: 8,
            total_errors: 0,
            avg_write_time: 1.343414306640625e-05,
            min_write_time: 1.1920928955078125e-06,
            max_write_time: 1.0967254638671875e-04,
            p95_write_time: 1.0967254638671875e-04,
            avg_read_time: 1.31671142578125e-04,
            min_read_time: 1.5497207641601562e-05,
            max_read_time: 3.0517578125e-04,
            p95_read_time: 3.0517578125e-04
        },
        cognee: {
            name: 'cognee',
            displayName: 'cognee',
            total_writes: 15,
            total_reads: 8,
            total_errors: 0,
            avg_write_time: 2.2330322265625e-06,
            min_write_time: 1.1920928955078125e-06,
            max_write_time: 9.5367431640625e-06,
            p95_write_time: 9.5367431640625e-06,
            avg_read_time: 2.2444772720336914e-05,
            min_read_time: 1.5497207641601562e-05,
            max_read_time: 3.0517578125e-05,
            p95_read_time: 3.0517578125e-05
        },
        local: {
            name: 'local',
            displayName: 'Local Embeddings',
            total_writes: 100,
            total_reads: 20,
            total_errors: 0,
            avg_write_time: 0.00940957546234131,
            min_write_time: 0.001,
            max_write_time: 0.05,
            p95_write_time: 0.02,
            avg_read_time: 0.0168154239654541,
            min_read_time: 0.005,
            max_read_time: 0.1,
            p95_read_time: 0.03
        }
    };
}

// Fonction pour calculer le score global d'un framework
function calculateGlobalScore(data) {
    // Score basé sur plusieurs facteurs
    const writeSpeed = 1 / (data.avg_write_time * 1e6); // Plus c'est petit, mieux c'est
    const readSpeed = 1 / (data.avg_read_time * 1e6);
    const errorRate = data.total_errors / (data.total_writes + data.total_reads);
    const errorScore = 1 - errorRate;

    // Normaliser et combiner les scores
    const normalizedWriteSpeed = Math.min(writeSpeed / 500, 1);
    const normalizedReadSpeed = Math.min(readSpeed / 50, 1);

    return (normalizedWriteSpeed * 0.3 + normalizedReadSpeed * 0.3 + errorScore * 0.4) * 100;
}

// Fonction pour formater le temps en microsecondes
function formatTime(seconds) {
    if (seconds < 1e-6) {
        return (seconds * 1e9).toFixed(2) + ' ns';
    } else if (seconds < 1e-3) {
        return (seconds * 1e6).toFixed(2) + ' μs';
    } else {
        return (seconds * 1e3).toFixed(2) + ' ms';
    }
}

// Fonction pour obtenir les frameworks actifs (filtrés)
function getActiveFrameworks() {
    const checkboxes = document.querySelectorAll('#frameworkFilter input[type="checkbox"]:checked');
    return Array.from(checkboxes).map(cb => cb.value);
}

// Fonction pour obtenir les données filtrées
function getFilteredData() {
    const activeFrameworks = getActiveFrameworks();
    const filtered = {};

    activeFrameworks.forEach(fw => {
        if (benchmarkData[fw]) {
            filtered[fw] = benchmarkData[fw];
        }
    });

    return filtered;
}

// Fonction pour mettre à jour les cartes de résumé
function updateSummaryCards(data) {
    const frameworks = Object.values(data);
    const totalFrameworks = frameworks.length;

    // Meilleure performance (basée sur le temps d'écriture + lecture moyen)
    let bestPerformance = '-';
    let bestScore = Infinity;

    frameworks.forEach(fw => {
        const score = fw.avg_write_time + fw.avg_read_time;
        if (score < bestScore) {
            bestScore = score;
            bestPerformance = fw.displayName;
        }
    });

    // Précision moyenne (basée sur le taux d'erreurs)
    let totalOps = 0;
    let totalErrors = 0;

    frameworks.forEach(fw => {
        totalOps += fw.total_writes + fw.total_reads;
        totalErrors += fw.total_errors;
    });

    const avgAccuracy = totalOps > 0 ? ((1 - totalErrors / totalOps) * 100).toFixed(1) : '0';

    // Total des opérations
    const totalOperations = frameworks.reduce((sum, fw) => sum + fw.total_writes + fw.total_reads, 0);

    // Mettre à jour le DOM
    document.getElementById('totalFrameworks').textContent = totalFrameworks;
    document.getElementById('bestPerformance').textContent = bestPerformance;
    document.getElementById('avgAccuracy').textContent = avgAccuracy + '%';
    document.getElementById('totalOperations').textContent = totalOperations;
}

// Fonction pour peupler le tableau de résultats
function populateResultsTable(data) {
    const tbody = document.querySelector('#resultsTable tbody');
    tbody.innerHTML = '';

    const frameworks = Object.values(data);

    frameworks.forEach(fw => {
        const row = document.createElement('tr');
        const globalScore = calculateGlobalScore(fw).toFixed(1);

        row.innerHTML = `
            <td><strong>${fw.displayName}</strong></td>
            <td>${fw.total_writes}</td>
            <td>${fw.total_reads}</td>
            <td>${fw.total_errors}</td>
            <td>${formatTime(fw.avg_write_time)}</td>
            <td>${formatTime(fw.avg_read_time)}</td>
            <td><span class="score-badge">${globalScore}%</span></td>
        `;
        tbody.appendChild(row);
    });
}

// Exporter les données en CSV
function exportToCSV() {
    const data = getFilteredData();
    const frameworks = Object.values(data);

    let csv = 'Framework,Écritures,Lectures,Erreurs,Temps Écriture Moy (μs),Temps Lecture Moy (μs),Score Global\n';

    frameworks.forEach(fw => {
        const globalScore = calculateGlobalScore(fw).toFixed(1);
        csv += `${fw.displayName},${fw.total_writes},${fw.total_reads},${fw.total_errors},${(fw.avg_write_time * 1e6).toFixed(2)},${(fw.avg_read_time * 1e6).toFixed(2)},${globalScore}\n`;
    });

    const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = 'benchmark_results.csv';
    link.click();
}

// Exporter les graphiques en PNG
function exportChartsToPNG() {
    const charts = ['performanceChart', 'radarChart', 'timeChart', 'operationsChart'];

    charts.forEach((chartId, index) => {
        setTimeout(() => {
            const canvas = document.getElementById(chartId);
            if (canvas) {
                const link = document.createElement('a');
                link.download = `${chartId}_${index + 1}.png`;
                link.href = canvas.toDataURL('image/png');
                link.click();
            }
        }, index * 500);
    });
}

// Initialisation
document.addEventListener('DOMContentLoaded', async () => {
    await loadBenchmarkData();
    updateSummaryCards(benchmarkData);
    populateResultsTable(benchmarkData);
});
