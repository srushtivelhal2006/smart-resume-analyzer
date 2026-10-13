/**
 * Smart Resume Analyzer - Chart.js Visualizations
 * SkillOrbit AI Capstone Project
 */

document.addEventListener('DOMContentLoaded', () => {
    const radarCanvas = document.getElementById('competencyRadarChart');
    if (!radarCanvas || !window.resumeChartData) return;

    const data = window.resumeChartData;

    new Chart(radarCanvas, {
        type: 'radar',
        data: {
            labels: data.labels,
            datasets: [
                {
                    label: 'Your Resume Score (%)',
                    data: data.candidateScores,
                    fill: true,
                    backgroundColor: 'rgba(37, 99, 235, 0.25)',
                    borderColor: 'rgb(37, 99, 235)',
                    pointBackgroundColor: 'rgb(37, 99, 235)',
                    pointBorderColor: '#fff',
                    pointHoverBackgroundColor: '#fff',
                    pointHoverBorderColor: 'rgb(37, 99, 235)',
                    borderWidth: 2
                },
                {
                    label: 'Industry Benchmark (%)',
                    data: data.benchmarkScores,
                    fill: true,
                    backgroundColor: 'rgba(148, 163, 184, 0.1)',
                    borderColor: 'rgba(100, 116, 139, 0.6)',
                    borderDash: [5, 5],
                    pointBackgroundColor: 'rgba(100, 116, 139, 0.8)',
                    pointBorderColor: '#fff',
                    borderWidth: 1.5
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                r: {
                    angleLines: {
                        color: 'rgba(226, 232, 240, 0.8)'
                    },
                    grid: {
                        color: 'rgba(226, 232, 240, 0.8)'
                    },
                    suggestedMin: 0,
                    suggestedMax: 100,
                    ticks: {
                        stepSize: 20,
                        backdropColor: 'transparent',
                        font: {
                            size: 10
                        }
                    },
                    pointLabels: {
                        font: {
                            family: "'Plus Jakarta Sans', sans-serif",
                            size: 11,
                            weight: '600'
                        },
                        color: '#334155'
                    }
                }
            },
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        font: {
                            family: "'Plus Jakarta Sans', sans-serif",
                            size: 12
                        },
                        boxWidth: 14,
                        padding: 15
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return `${context.dataset.label}: ${context.raw}%`;
                        }
                    }
                }
            }
        }
    });
});
