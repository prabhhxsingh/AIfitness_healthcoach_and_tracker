(() => {
    const STORAGE_KEY = "ai-fitness-theme";
    const root = document.documentElement;
    const toggle = document.getElementById("themeToggle");

    const prefersLight = window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches;
    const saved = localStorage.getItem(STORAGE_KEY);
    const initial = saved || (prefersLight ? "light" : "dark");

    const applyTheme = theme => {
        root.setAttribute("data-theme", theme);
        localStorage.setItem(STORAGE_KEY, theme);
        document.body.classList.remove("theme-transition");
        void document.body.offsetWidth; // reflow
        document.body.classList.add("theme-transition");
        window.setTimeout(() => document.body.classList.remove("theme-transition"), 400);
    };

    applyTheme(initial);

    toggle?.addEventListener("click", () => {
        const current = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
        applyTheme(current);
    });

    window.addEventListener("storage", evt => {
        if (evt.key === STORAGE_KEY && evt.newValue) {
            applyTheme(evt.newValue);
        }
    });
})();

