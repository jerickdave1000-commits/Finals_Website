
// =====================================
// 1. AVERAGE CGPA BY MAJOR
// =====================================

const majorCanvas = document.getElementById("majorChart");

new Chart(majorCanvas, {
    type: "bar",

    data: {
        labels: majorLabels,

        datasets: [{
            label: "Average Final CGPA",
            data: majorValues,
            backgroundColor: "#3b82f6",
            borderRadius: 5
        }]
    },

    options: {
        responsive: true,
        maintainAspectRatio: true,

        scales: {
            y: {
                beginAtZero: true,
                title: {
                    display: true,
                    text: "Average CGPA"
                }
            }
        }
    }
});


// =====================================
// 2. STUDENT COUNT BY MAJOR
// =====================================

const countCanvas = document.getElementById("countChart");

new Chart(countCanvas, {
    type: "doughnut",

    data: {
        labels: countLabels,

        datasets: [{
            label: "Number of Students",
            data: countValues,
            backgroundColor: [
                "#3b82f6",
                "#10b981",
                "#f59e0b",
                "#8b5cf6",
                "#ef4444",
                "#06b6d4",
                "#ec4899"
            ]
        }]
    },

    options: {
        responsive: true,
        maintainAspectRatio: true
    }
});


// =====================================
// 3. STUDY HOURS VS FINAL CGPA
// =====================================

const scatterCanvas = document.getElementById("scatterChart");

new Chart(scatterCanvas, {
    type: "scatter",

    data: {
        datasets: [{
            label: "Student Performance",
            data: scatterData,
            backgroundColor: "#8b5cf6",
            pointRadius: 4
        }]
    },

    options: {
        responsive: true,

        scales: {
            x: {
                title: {
                    display: true,
                    text: "Study Hours Per Day"
                }
            },

            y: {
                title: {
                    display: true,
                    text: "Final CGPA"
                }
            }
        }
    }
});


// =====================================
// 4. STUDENT TABLE SEARCH
// =====================================

const searchInput = document.getElementById("searchInput");
const studentTable = document.getElementById("studentTable");

searchInput.addEventListener("input", function () {

    const searchValue = this.value.toLowerCase();

    const rows = studentTable.querySelectorAll("tbody tr");

    rows.forEach(function (row) {

        const rowText = row.textContent.toLowerCase();

        if (rowText.includes(searchValue)) {
            row.style.display = "";
        } else {
            row.style.display = "none";
        }

    });

});




/* DAY 3: FILTERABLE CORRELATION HEATMAP */

const heatmapCanvas = document.getElementById("correlationHeatmap");
const heatmapFilter = document.getElementById("heatmapFilter");

if (heatmapCanvas && heatmapFilter) {

    const variables = Object.keys(correlationData);

    console.log("Correlation variables:", variables);

    // Populate dropdown
    variables.forEach(variable => {
        const option = document.createElement("option");
        option.value = variable;
        option.textContent = variable;
        heatmapFilter.appendChild(option);
    });

    function createHeatmap(selectedVariable = "all") {
        const description = document.getElementById("heatmapDescription");

        console.log("Selected filter:", selectedVariable);

        if (description) {
            description.textContent = selectedVariable === "all"
                ? "Showing correlations among all numerical variables."
                : `Showing correlations involving ${selectedVariable} only.`;
        } else {
            console.error("heatmapDescription element not found!");
        }
        const points = [];

        variables.forEach((row, y) => {
            variables.forEach((column, x) => {

                if (
                    selectedVariable === "all" ||
                    row === selectedVariable ||
                    column === selectedVariable
                ) {
                    points.push({
                        x: x,
                        y: y,
                        v: correlationData[row][column]
                    });
                }

            });
        });

        if (window.heatmapChart) {
            window.heatmapChart.destroy();
        }

        window.heatmapChart = new Chart(heatmapCanvas, {
            type: "matrix",

            data: {
                datasets: [{
                    label: "Correlation",
                    data: points,

                    backgroundColor: context => {
                        const value = context.raw.v;

                        return value >= 0
                            ? `rgba(37, 99, 235, ${Math.abs(value)})`
                            : `rgba(220, 38, 38, ${Math.abs(value)})`;
                    },

                   width: context => {
                 const area = context.chart.chartArea;
                    if (!area) return 20;
                    return Math.max(5, area.width / variables.length - 2);
                },

                height: context => {
                    const area = context.chart.chartArea;
                    if (!area) return 20;
                    return Math.max(5, area.height / variables.length - 2);
                }
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                scales: {
                    x: {
                        type: "linear",
                        position: "top",
                        min: -0.5,
                        max: variables.length - 0.5,
                    title: {
                        display: true,
                        text: "Variables (X-axis)"
                        },
                        ticks: {
                            stepSize: 1,
                            callback: value => variables[value] || ""
                        }
                    },

                    y: {
                        type: "linear",
                        min: -0.5,
                        max: variables.length - 0.5,
                        reverse: true,
                        title: {
                            display: true,
                            text: "Variables (Y-axis)"
                        },
                        ticks: {
                            stepSize: 1,
                            callback: value => variables[value] || ""
                        }
                    }
                },

                plugins: {
                    legend: {
                        display: false
                    },

                    tooltip: {
                        callbacks: {
                            title: items => {
                                const point = items[0].raw;

                                return variables[point.y] +
                                    " vs " + variables[point.x];
                            },

                            label: context =>
                                "Correlation: " +
                                context.raw.v.toFixed(2)
                        }
                    }
                }
            }
        });
    }

    createHeatmap();
    
    heatmapFilter.addEventListener("change", function() {
        console.log("Dropdown value:", this.value);
        createHeatmap(this.value);
    });
}

/* BACK TO TOP BUTTON */

document.addEventListener("DOMContentLoaded", function() {

    const backToTopButton = document.getElementById("backToTop");

    if (!backToTopButton) {
        console.error("Back to Top button not found!");
        return;
    }

    window.addEventListener("scroll", function() {
        if (window.scrollY > 300) {
            backToTopButton.style.display = "block";
        } else {
            backToTopButton.style.display = "none";
        }
    });

    backToTopButton.addEventListener("click", function() {
        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });
    });

});



/* COSALUS: ACTIVE NAVIGATION INDICATOR */

document.addEventListener("DOMContentLoaded", function () {

    const sections = document.querySelectorAll(
        "#overview, #charts, #students, #analysis"
    );

    const navLinks = document.querySelectorAll(".nav-link");

    const observer = new IntersectionObserver(
        entries => {

            entries.forEach(entry => {

                if (entry.isIntersecting) {

                    navLinks.forEach(link => {
                        link.classList.remove("active");
                    });

                    const activeLink = document.querySelector(
                        `.nav-link[href="#${entry.target.id}"]`
                    );

                    if (activeLink) {
                        activeLink.classList.add("active");
                    }

                }

            });

        },
        {
            rootMargin: "-20% 0px -65% 0px"
        }
    );

    sections.forEach(section => {
        observer.observe(section);
    });

});
