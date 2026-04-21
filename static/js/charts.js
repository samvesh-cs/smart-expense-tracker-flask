(function () {
    const chartColors = [
        "#79c0ff",
        "#f5b942",
        "#7ee787",
        "#ff9b8a",
        "#c297ff",
        "#66d9e8",
        "#f778ba"
    ];

    function formatCurrency(value) {
        return `\u20B9${Number(value).toFixed(2)}`;
    }

    function createBarChart(canvasId, labels, values) {
        const canvas = document.getElementById(canvasId);
        if (!canvas || !labels.length) {
            return;
        }

        new Chart(canvas, {
            type: "bar",
            data: {
                labels,
                datasets: [{
                    label: "Expenses",
                    data: values,
                    backgroundColor: chartColors,
                    borderRadius: 10,
                    borderSkipped: false
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                animation: { duration: 900 },
                plugins: {
                    legend: { display: false },
                    tooltip: {
                        callbacks: {
                            label: (context) => formatCurrency(context.parsed.y)
                        }
                    }
                },
                scales: {
                    x: {
                        ticks: { color: "#9cafc9" },
                        grid: { display: false }
                    },
                    y: {
                        ticks: {
                            color: "#9cafc9",
                            callback: (value) => `\u20B9${value}`
                        },
                        grid: { color: "rgba(147, 176, 220, 0.10)" }
                    }
                }
            }
        });
    }

    function createPieChart(canvasId, labels, values) {
        const canvas = document.getElementById(canvasId);
        if (!canvas || !labels.length) {
            return;
        }

        new Chart(canvas, {
            type: "pie",
            data: {
                labels,
                datasets: [{
                    data: values,
                    backgroundColor: chartColors,
                    borderColor: "#0f1b2d",
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                animation: { duration: 900 },
                plugins: {
                    legend: {
                        position: "bottom",
                        labels: { color: "#edf3ff", padding: 16 }
                    },
                    tooltip: {
                        callbacks: {
                            label: (context) => `${context.label}: ${formatCurrency(context.parsed)}`
                        }
                    }
                }
            }
        });
    }

    function createMonthlyBudgetChart(canvasId, labels, spendingValues, budgetValues) {
        const canvas = document.getElementById(canvasId);
        if (!canvas || !labels.length) {
            return;
        }

        new Chart(canvas, {
            type: "line",
            data: {
                labels,
                datasets: [
                    {
                        label: "Monthly spending",
                        data: spendingValues,
                        borderColor: "#79c0ff",
                        backgroundColor: "rgba(121, 192, 255, 0.18)",
                        tension: 0.3,
                        fill: true,
                        pointRadius: 4,
                        pointHoverRadius: 6,
                    },
                    {
                        label: "Monthly budget",
                        data: budgetValues,
                        borderColor: "#f5b942",
                        backgroundColor: "rgba(245, 185, 66, 0.10)",
                        tension: 0,
                        fill: false,
                        pointRadius: 3,
                        pointHoverRadius: 5,
                        borderDash: [8, 6],
                    }
                ]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                animation: { duration: 900 },
                plugins: {
                    legend: {
                        labels: { color: "#edf3ff" }
                    },
                    tooltip: {
                        callbacks: {
                            label: (context) => formatCurrency(context.parsed.y)
                        }
                    }
                },
                scales: {
                    x: {
                        ticks: { color: "#9cafc9" },
                        grid: { display: false }
                    },
                    y: {
                        ticks: {
                            color: "#9cafc9",
                            callback: (value) => `\u20B9${value}`
                        },
                        grid: { color: "rgba(147, 176, 220, 0.10)" }
                    }
                }
            }
        });
    }

    window.renderExpenseCharts = function renderExpenseCharts(config) {
        if (!config || !config.chartData) {
            return;
        }

        const chartData = config.chartData;

        if (config.mode === "dashboard") {
            createBarChart("dashboardBarChart", chartData.category_labels, chartData.category_values);
            createPieChart("dashboardPieChart", chartData.category_labels, chartData.category_values);
        }

        if (config.mode === "analysis") {
            createBarChart("analysisBarChart", chartData.category_labels, chartData.category_values);
            createPieChart("analysisPieChart", chartData.category_labels, chartData.category_values);
            createMonthlyBudgetChart(
                "analysisLineChart",
                chartData.monthly_labels,
                chartData.monthly_values,
                chartData.monthly_budget_values
            );
        }

        if (config.mode === "monthly-summary") {
            createMonthlyBudgetChart(
                "monthlySummaryLineChart",
                chartData.monthly_labels,
                chartData.monthly_values,
                chartData.monthly_budget_values
            );
        }
    };
})();
