async function loadDashboard() {
    try {
        const response = await fetch("/api/data");

        if (!response.ok) {
            throw new Error("Erreur lors du chargement des donnees");
        }

        const data = await response.json();

        // Mise a jour des indicateurs
        const stats = document.querySelectorAll(".stats .card p");

        stats[0].textContent =
            data.total_revenue.toLocaleString("fr-FR") + " DH";
        stats[1].textContent = data.total_sales;
        stats[2].textContent = data.total_quantity;
        stats[3].textContent = data.top_product.name;

        // Chiffre d'affaires par produit
        new Chart(document.getElementById("productChart"), {
            type: "bar",
            data: {
                labels: data.products.map(p => p.name),
                datasets: [{
                    label: "Chiffre d'affaires (DH)",
                    data: data.products.map(p => p.revenue),
                    backgroundColor: "#2563eb"
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                }
            }
        });

        // Chiffre d'affaires par categorie
        new Chart(document.getElementById("categoryChart"), {
            type: "doughnut",
            data: {
                labels: data.categories.map(c => c.name),
                datasets: [{
                    data: data.categories.map(c => c.revenue),
                    backgroundColor: ["#2563eb", "#f59e0b"]
                }]
            },
            options: {
                responsive: true
            }
        });

        // Quantite vendue par produit
        new Chart(document.getElementById("quantityChart"), {
            type: "bar",
            data: {
                labels: data.products.map(p => p.name),
                datasets: [{
                    label: "Quantite vendue",
                    data: data.products.map(p => p.quantity),
                    backgroundColor: "#0d9488"
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                }
            }
        });

        // Chiffre d'affaires par date
        new Chart(document.getElementById("dateChart"), {
            type: "line",
            data: {
                labels: data.dates.map(d => d.date),
                datasets: [{
                    label: "Chiffre d'affaires (DH)",
                    data: data.dates.map(d => d.revenue),
                    borderColor: "#8b5cf6",
                    backgroundColor: "rgba(139, 92, 246, 0.15)",
                    fill: true,
                    tension: 0.3
                }]
            },
            options: {
                responsive: true,
                scales: {
                    x: {
                        ticks: {
                            maxRotation: 45,
                            minRotation: 45
                        }
                    }
                }
            }
        });

        console.log("Dashboard charge depuis Hadoop avec succes!");

    } catch (error) {
        console.error("Erreur Dashboard:", error);
    }
}

loadDashboard();
