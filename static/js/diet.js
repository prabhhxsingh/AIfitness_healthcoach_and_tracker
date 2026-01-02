(() => {
    document.addEventListener("DOMContentLoaded", () => {
        const dietCard = document.querySelector(".diet-card");
        const saveBtn = document.getElementById("savePlanBtn");

        if (dietCard) {
            dietCard.addEventListener("click", () => {
                dietCard.classList.toggle("flipped");
            });
            dietCard.addEventListener("keyup", evt => {
                if (evt.key === "Enter" || evt.key === " ") {
                    dietCard.classList.toggle("flipped");
                }
            });
            dietCard.setAttribute("tabindex", "0");
        }

        saveBtn?.addEventListener("click", () => {
            if (window.showToast) {
                window.showToast("Plan saved to your vault ✨ (coming soon)", "success");
            }
        });

        if (window.gsap) {
            const items = document.querySelectorAll(".routine-item");
            gsap.from(items, {
                opacity: 0,
                x: -20,
                stagger: 0.08,
                duration: 0.4,
                ease: "power2.out",
                scrollTrigger: {
                    trigger: ".workout-card",
                    start: "top 80%"
                }
            });
        }
    });
})();

