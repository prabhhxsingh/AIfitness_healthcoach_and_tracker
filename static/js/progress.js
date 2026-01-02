(() => {
    const neonColor = (variableFallback, fallback) => getComputedStyle(document.documentElement).getPropertyValue(variableFallback)?.trim() || fallback;

    const buildChart = (ctx, config) => {
        if (!ctx || !window.Chart) return null;
        return new Chart(ctx, config);
    };

    const hydrateCharts = data => {
        if (!Array.isArray(data) || !data.length) return;
        const labels = data.map(d => d.date.slice(5));
        const water = data.map(d => d.water);
        const sleep = data.map(d => d.sleep);
        const workouts = data.map(d => d.workout_done * 100);

        buildChart(document.getElementById("waterChart"), {
            type: "bar",
            data: {
                labels,
                datasets: [{
                    label: "Water (L)",
                    data: water,
                    backgroundColor: "rgba(0, 255, 255, 0.6)",
                    borderRadius: 8
                }]
            },
            options: {
                animation: { duration: 900, easing: "easeOutQuart" },
                scales: {
                    y: {
                        ticks: { color: neonColor("--text-secondary", "#9fb3ff") },
                        grid: { color: "rgba(0, 255, 255, 0.08)" }
                    },
                    x: {
                        ticks: { color: neonColor("--text-muted", "#7381a4") },
                        grid: { display: false }
                    }
                },
                plugins: {
                    legend: { labels: { color: neonColor("--text-secondary", "#9fb3ff") } }
                }
            }
        });

        buildChart(document.getElementById("sleepChart"), {
            type: "line",
            data: {
                labels,
                datasets: [{
                    label: "Sleep (hrs)",
                    data: sleep,
                    borderColor: "rgba(168, 85, 247, 0.9)",
                    backgroundColor: "rgba(168, 85, 247, 0.2)",
                    tension: 0.4,
                    fill: true,
                    pointRadius: 4
                }]
            },
            options: {
                animation: { duration: 900, easing: "easeInOutQuart" },
                scales: {
                    y: {
                        ticks: { color: neonColor("--text-secondary", "#9fb3ff") },
                        grid: { color: "rgba(168, 85, 247, 0.1)" }
                    },
                    x: {
                        ticks: { color: neonColor("--text-muted", "#7381a4") },
                        grid: { display: false }
                    }
                },
                plugins: {
                    legend: { labels: { color: neonColor("--text-secondary", "#9fb3ff") } }
                }
            }
        });

        buildChart(document.getElementById("workoutChart"), {
            type: "bar",
            data: {
                labels,
                datasets: [{
                    label: "Workout completion (%)",
                    data: workouts,
                    backgroundColor: "rgba(41, 121, 255, 0.75)",
                    borderRadius: 8
                }]
            },
            options: {
                scales: {
                    y: {
                        ticks: { color: neonColor("--text-secondary", "#9fb3ff"), callback: value => `${value}%` },
                        grid: { color: "rgba(41, 121, 255, 0.1)" },
                        max: 110
                    },
                    x: {
                        ticks: { color: neonColor("--text-muted", "#7381a4") },
                        grid: { display: false }
                    }
                },
                plugins: {
                    legend: { labels: { color: neonColor("--text-secondary", "#9fb3ff") } }
                }
            }
        });
    };

    const fetchWeeklyData = async () => {
        try {
            const res = await fetch("/weekly_data");
            if (!res.ok) throw new Error("Network response not ok");
            const payload = await res.json();
            hydrateCharts(payload);
        } catch (error) {
            console.error(error);
            window.showToast?.("Unable to load weekly insights right now.", "info");
        }
    };

    const initFormAnimation = () => {
        const form = document.querySelector(".progress-form");
        if (form && window.gsap) {
            gsap.from(form.elements, {
                opacity: 0,
                y: 20,
                stagger: 0.05,
                duration: 0.45,
                ease: "power2.out",
                scrollTrigger: {
                    trigger: form,
                    start: "top 85%",
                }
            });
        }
    };

    document.addEventListener("DOMContentLoaded", () => {
        fetchWeeklyData();
        initFormAnimation();
        if (window.__progressSaved === true || window.__progressSaved === "true") {
            window.showToast?.("Progress saved successfully ✨", "success");
        }
    });
})();

