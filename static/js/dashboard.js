(() => {
    const select = (sel, parent = document) => parent.querySelector(sel);
    const selectAll = (sel, parent = document) => Array.from(parent.querySelectorAll(sel));

    const initCarousel = () => {
        const container = select("#tipCarousel");
        if (!container) return;
        const slides = selectAll(".carousel-item", container);
        if (slides.length <= 1) return;
        let index = 0;
        setInterval(() => {
            slides[index].classList.remove("active");
            index = (index + 1) % slides.length;
            slides[index].classList.add("active");
        }, 4500);
    };

    const initMacroChart = () => {
        const ctx = document.getElementById("macroChart");
        if (!ctx || !window.Chart) return;
        const gradient = ctx.getContext("2d").createLinearGradient(0, 0, 0, 200);
        gradient.addColorStop(0, "rgba(0, 255, 255, 0.6)");
        gradient.addColorStop(1, "rgba(41, 121, 255, 0.2)");
        new Chart(ctx, {
            type: "doughnut",
            data: {
                labels: ["Protein", "Carbs", "Fats"],
                datasets: [{
                    data: [35, 45, 20],
                    backgroundColor: [
                        "rgba(0, 255, 255, 0.85)",
                        "rgba(41, 121, 255, 0.85)",
                        "rgba(168, 85, 247, 0.85)"
                    ],
                    borderWidth: 0,
                    hoverOffset: 10
                }]
            },
            options: {
                cutout: "65%",
                plugins: {
                    legend: {
                        labels: {
                            color: getComputedStyle(document.documentElement).getPropertyValue("--text-secondary")
                        }
                    }
                }
            }
        });
    };

    const initPlanFormReveal = () => {
        const form = select(".plan-generator .glass-form");
        if (!form) return;
        if (window.gsap) {
            gsap.from(form.elements, {
                opacity: 0,
                y: 18,
                stagger: 0.08,
                duration: 0.6,
                ease: "power2.out",
                scrollTrigger: {
                    trigger: form,
                    start: "top 85%"
                }
            });
        }
    };

    document.addEventListener("DOMContentLoaded", () => {
        initCarousel();
        initMacroChart();
        initPlanFormReveal();
    });
})();

