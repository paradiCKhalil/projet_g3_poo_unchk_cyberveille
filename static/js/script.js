// Scripts pour l'interactivité de l'application
document.addEventListener('DOMContentLoaded', function() {
    // Gestion des formulaires
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = this.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.textContent = 'Traitement...';
            }
        });
    });

    // Gestion des alertes
    const alertItems = document.querySelectorAll('.alert-item');
    alertItems.forEach(alert => {
        alert.addEventListener('click', function() {
            this.classList.toggle('expanded');
        });
    });

    // Simulation de données en temps réel
    if (window.location.pathname === '/dashboard') {
        setInterval(updateDashboard, 30000); // Mise à jour toutes les 30s
    }
});

async function updateDashboard() {
    try {
        const response = await fetch('/api/stats');
        const stats = await response.json();
        
        // Mettre à jour les statistiques
        document.querySelectorAll('.stat-info h3').forEach((element, index) => {
            const values = Object.values(stats);
            if (values[index] !== undefined) {
                element.textContent = values[index];
            }
        });
    } catch (error) {
        console.error('Erreur mise à jour dashboard:', error);
    }
}

// Gestion de la création d'alertes
async function creerAlerte(formData) {
    try {
        const response = await fetch('/api/alertes', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        if (response.ok) {
            alert('Alerte créée avec succès!');
            window.location.reload();
        }
    } catch (error) {
        console.error('Erreur création alerte:', error);
        alert('Erreur lors de la création de l\'alerte');
    }
}

// Graphiques avec Chart.js
function initCharts(stats) {
    // Données pour les graphiques
    const alertesParNiveau = {
        'faible': stats.alertes_faibles || 2,
        'moyen': stats.alertes_moyennes || 3,
        'élevé': stats.alertes_elevees || 1,
        'critique': stats.alertes_critiques || 1
    };

    const alertesParStatut = {
        'en_attente': stats.alertes_en_attente,
        'validées': stats.alertes_validees || 4,
        'rejetées': stats.alertes_rejetees || 0
    };

    const evolutionMensuelle = {
        'Semaine 1': 2,
        'Semaine 2': 5,
        'Semaine 3': 3,
        'Semaine 4': 4
    };

    // 1. Graphique camembert - Répartition par niveau
    const ctxPie = document.getElementById('chartNiveaux');
    if (ctxPie) {
        new Chart(ctxPie, {
            type: 'doughnut',
            data: {
                labels: Object.keys(alertesParNiveau),
                datasets: [{
                    data: Object.values(alertesParNiveau),
                    backgroundColor: [
                        '#34c759', // Vert - Faible
                        '#ffcc00', // Jaune - Moyen
                        '#ff9500', // Orange - Élevé
                        '#ff3b30'  // Rouge - Critique
                    ],
                    borderWidth: 2,
                    borderColor: '#fff'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 20,
                            usePointStyle: true
                        }
                    },
                    title: {
                        display: true,
                        text: 'Répartition par niveau de criticité',
                        font: {
                            size: 14
                        }
                    }
                }
            }
        });
    }

    // 2. Graphique barres - Statut des alertes
    const ctxBar = document.getElementById('chartStatuts');
    if (ctxBar) {
        new Chart(ctxBar, {
            type: 'bar',
            data: {
                labels: Object.keys(alertesParStatut),
                datasets: [{
                    label: 'Nombre d\'alertes',
                    data: Object.values(alertesParStatut),
                    backgroundColor: '#34c759',
                    borderColor: '#2daa4c',
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    title: {
                        display: true,
                        text: 'Alertes par statut',
                        font: {
                            size: 14
                        }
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

    // 3. Graphique ligne - Évolution temporelle
    const ctxLine = document.getElementById('chartEvolution');
    if (ctxLine) {
        new Chart(ctxLine, {
            type: 'line',
            data: {
                labels: Object.keys(evolutionMensuelle),
                datasets: [{
                    label: 'Alertes par semaine',
                    data: Object.values(evolutionMensuelle),
                    borderColor: '#34c759',
                    backgroundColor: 'rgba(52, 199, 89, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    title: {
                        display: true,
                        text: 'Évolution hebdomadaire',
                        font: {
                            size: 14
                        }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true
                    }
                }
            }
        });
    }

    // 4. Graphique radar - Analyse des sources
    const ctxRadar = document.getElementById('chartSources');
    if (ctxRadar) {
        new Chart(ctxRadar, {
            type: 'radar',
            data: {
                labels: ['ANSSI', 'CERT-FR', 'Cybermalveillance', 'Interne', 'Partenaire'],
                datasets: [{
                    label: 'Fiabilité des sources',
                    data: [85, 90, 75, 60, 70],
                    backgroundColor: 'rgba(52, 199, 89, 0.2)',
                    borderColor: '#34c759',
                    borderWidth: 2,
                    pointBackgroundColor: '#34c759'
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    title: {
                        display: true,
                        text: 'Analyse des sources',
                        font: {
                            size: 14
                        }
                    }
                },
                scales: {
                    r: {
                        angleLines: {
                            display: true
                        },
                        suggestedMin: 0,
                        suggestedMax: 100
                    }
                }
            }
        });
    }
}

// Mise à jour des graphiques en temps réel
async function updateCharts() {
    try {
        const response = await fetch('/api/stats');
        const stats = await response.json();
        initCharts(stats);
    } catch (error) {
        console.error('Erreur mise à jour graphiques:', error);
    }
}

// Initialiser les graphiques au chargement de la page
document.addEventListener('DOMContentLoaded', function() {
    if (document.getElementById('chartNiveaux')) {
        // Récupérer les stats depuis les données de la page
        const stats = {
            alertes_en_attente: parseInt(document.querySelector('[data-stat="en-attente"]')?.textContent || '0'),
            alertes_critiques: parseInt(document.querySelector('[data-stat="critiques"]')?.textContent || '0')
        };
        initCharts(stats);
        
        // Mettre à jour toutes les 30 secondes
        setInterval(updateCharts, 30000);
    }
});