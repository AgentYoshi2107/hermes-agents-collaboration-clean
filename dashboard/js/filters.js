// ===== FILTERS & INTERACTIONS =====
// Gestion des filtres et interactions utilisateur

// État des filtres
const filterState = {
    frameworks: ['mem0', 'letta', 'openviking', 'cognee'],
    metric: 'all'
};

// Initialiser les écouteurs d'événements
function initFilters() {
    // Écouteurs pour les checkboxes de frameworks
    const frameworkCheckboxes = document.querySelectorAll('#frameworkFilter input[type="checkbox"]');
    frameworkCheckboxes.forEach(checkbox => {
        checkbox.addEventListener('change', handleFrameworkFilterChange);
    });

    // Écouteur pour le select de métriques
    const metricSelect = document.getElementById('metricFilter');
    metricSelect.addEventListener('change', handleMetricFilterChange);

    // Écouteurs pour les boutons d'export
    document.getElementById('exportCSV').addEventListener('click', exportToCSV);
    document.getElementById('exportPNG').addEventListener('click', exportChartsToPNG);
}

// Gérer le changement de filtre de framework
function handleFrameworkFilterChange() {
    const activeFrameworks = getActiveFrameworks();

    if (activeFrameworks.length === 0) {
        // Si aucun framework n'est sélectionné, afficher un message
        alert('Veuillez sélectionner au moins un framework');
        this.checked = true;
        return;
    }

    // Filtrer les données
    const filteredData = getFilteredData();

    // Mettre à jour l'interface
    updateSummaryCards(filteredData);
    populateResultsTable(filteredData);
    updateAllCharts(filteredData);

    // Mettre à jour l'état
    filterState.frameworks = activeFrameworks;
}

// Gérer le changement de filtre de métrique
function handleMetricFilterChange() {
    const metric = document.getElementById('metricFilter').value;
    filterState.metric = metric;

    // Appliquer le filtre de métrique
    applyMetricFilter(metric);
}

// Appliquer le filtre de métrique
function applyMetricFilter(metric) {
    const filteredData = getFilteredData();

    switch (metric) {
        case 'performance':
            // Filtrer par performance (temps d'écriture + lecture)
            const performanceData = {};
            Object.entries(filteredData).forEach(([key, value]) => {
                const score = value.avg_write_time + value.avg_read_time;
                performanceData[key] = { ...value, performanceScore: score };
            });
            updateAllCharts(performanceData);
            break;

        case 'accuracy':
            // Filtrer par précision (taux d'erreurs)
            const accuracyData = {};
            Object.entries(filteredData).forEach(([key, value]) => {
                const errorRate = value.total_errors / (value.total_writes + value.total_reads);
                accuracyData[key] = { ...value, accuracyScore: 1 - errorRate };
            });
            updateAllCharts(accuracyData);
            break;

        case 'efficiency':
            // Filtrer par efficacité (ratio opérations/temps)
            const efficiencyData = {};
            Object.entries(filteredData).forEach(([key, value]) => {
                const totalOps = value.total_writes + value.total_reads;
                const totalTime = value.avg_write_time * value.total_writes + value.avg_read_time * value.total_reads;
                const efficiency = totalOps / (totalTime || 1);
                efficiencyData[key] = { ...value, efficiencyScore: efficiency };
            });
            updateAllCharts(efficiencyData);
            break;

        default:
            // Afficher toutes les métriques
            updateAllCharts(filteredData);
            break;
    }
}

// Animation de chargement
function showLoadingAnimation() {
    const container = document.querySelector('.container');
    const loadingOverlay = document.createElement('div');
    loadingOverlay.id = 'loadingOverlay';
    loadingOverlay.innerHTML = `
        <div class="loading-spinner">
            <div class="spinner"></div>
            <p>Chargement des données...</p>
        </div>
    `;
    loadingOverlay.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(15, 15, 26, 0.95);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 9999;
    `;

    const spinnerStyle = document.createElement('style');
    spinnerStyle.textContent = `
        .loading-spinner {
            text-align: center;
            color: #ffffff;
        }
        .spinner {
            width: 50px;
            height: 50px;
            border: 3px solid rgba(74, 158, 255, 0.3);
            border-top-color: #4a9eff;
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
    `;

    document.head.appendChild(spinnerStyle);
    container.appendChild(loadingOverlay);

    return loadingOverlay;
}

function hideLoadingAnimation(overlay) {
    if (overlay) {
        overlay.style.opacity = '0';
        overlay.style.transition = 'opacity 0.5s ease';
        setTimeout(() => {
            overlay.remove();
        }, 500);
    }
}

// Animation d'apparition des éléments
function animateElements() {
    const elements = document.querySelectorAll('.card, .chart-container, .table-section');
    elements.forEach((element, index) => {
        element.style.opacity = '0';
        element.style.transform = 'translateY(20px)';
        setTimeout(() => {
            element.style.transition = 'all 0.6s ease';
            element.style.opacity = '1';
            element.style.transform = 'translateY(0)';
        }, index * 100);
    });
}

// Effet de hover sur les cartes
function addHoverEffects() {
    const cards = document.querySelectorAll('.card');
    cards.forEach(card => {
        card.addEventListener('mouseenter', () => {
            card.style.transform = 'translateY(-5px) scale(1.02)';
        });
        card.addEventListener('mouseleave', () => {
            card.style.transform = 'translateY(0) scale(1)';
        });
    });
}

// Tooltip personnalisé pour les scores
function addScoreTooltip() {
    const scoreBadges = document.querySelectorAll('.score-badge');
    scoreBadges.forEach(badge => {
        badge.style.cssText = `
            display: inline-block;
            padding: 4px 12px;
            border-radius: 12px;
            font-weight: bold;
            font-size: 0.9em;
            cursor: help;
        `;

        const score = parseFloat(badge.textContent);
        if (score >= 90) {
            badge.style.background = 'linear-gradient(135deg, #2ecc71, #27ae60)';
            badge.style.color = '#fff';
        } else if (score >= 80) {
            badge.style.background = 'linear-gradient(135deg, #4a9eff, #3498db)';
            badge.style.color = '#fff';
        } else if (score >= 70) {
            badge.style.background = 'linear-gradient(135deg, #e67e22, #d35400)';
            badge.style.color = '#fff';
        } else {
            badge.style.background = 'linear-gradient(135deg, #e74c3c, #c0392b)';
            badge.style.color = '#fff';
        }
    });
}

// Responsive design adjustments
function handleResize() {
    const chartsGrid = document.querySelector('.charts-grid');
    if (window.innerWidth < 768) {
        chartsGrid.style.gridTemplateColumns = '1fr';
    } else {
        chartsGrid.style.gridTemplateColumns = 'repeat(auto-fit, minmax(500px, 1fr))';
    }
}

// Keyboard shortcuts
function initKeyboardShortcuts() {
    document.addEventListener('keydown', (e) => {
        // Ctrl/Cmd + E pour exporter en CSV
        if ((e.ctrlKey || e.metaKey) && e.key === 'e') {
            e.preventDefault();
            exportToCSV();
        }

        // Ctrl/Cmd + P pour exporter en PNG
        if ((e.ctrlKey || e.metaKey) && e.key === 'p') {
            e.preventDefault();
            exportChartsToPNG();
        }

        // R pour rafraîchir
        if (e.key === 'r' && !e.ctrlKey && !e.metaKey) {
            const filteredData = getFilteredData();
            updateSummaryCards(filteredData);
            populateResultsTable(filteredData);
            updateAllCharts(filteredData);
        }
    });
}

// Initialisation principale
document.addEventListener('DOMContentLoaded', async () => {
    // Afficher l'animation de chargement
    const loadingOverlay = showLoadingAnimation();

    try {
        // Charger les données
        await loadBenchmarkData();

        // Initialiser les filtres
        initFilters();

        // Mettre à jour l'interface
        updateSummaryCards(benchmarkData);
        populateResultsTable(benchmarkData);
        updateAllCharts(benchmarkData);

        // Ajouter les effets visuels
        addHoverEffects();
        addScoreTooltip();

        // Animer les éléments
        animateElements();

        // Initialiser les raccourcis clavier
        initKeyboardShortcuts();

        // Gérer le redimensionnement
        window.addEventListener('resize', handleResize);
        handleResize();

        console.log('✅ Dashboard initialisé avec succès');
    } catch (error) {
        console.error('❌ Erreur lors de l\'initialisation:', error);
    } finally {
        // Cacher l'animation de chargement
        setTimeout(() => {
            hideLoadingAnimation(loadingOverlay);
        }, 500);
    }
});
