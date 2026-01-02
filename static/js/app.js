(() => {
    const doc = document;

    const select = (selector, parent = doc) => parent.querySelector(selector);
    const selectAll = (selector, parent = doc) => Array.from(parent.querySelectorAll(selector));

    const createToast = (message, type = "info") => {
        const container = select("#toastContainer");
        if (!container) return;
        const toast = doc.createElement("div");
        toast.className = `toast ${type}`;
        toast.innerHTML = `<span>${message}</span>`;
        container.appendChild(toast);
        setTimeout(() => toast.remove(), 4200);
    };
    window.showToast = createToast;

    // ✨ NEW — “Greet Me” button function
    const initVoiceGreeting = () => {
        const btn = select("#voiceGreetingBtn");
        if (!btn || !("speechSynthesis" in window)) {
            btn?.setAttribute("hidden", "true");
            return;
        }

        const greetings = [
            "Welcome back, Nova’s here to guide you today.",
            "Hey, ready to dominate your session?",
            "Let's crush your goals — one rep at a time!"
        ];

        btn.addEventListener("click", () => {
            const msg = new SpeechSynthesisUtterance(greetings[Math.floor(Math.random() * greetings.length)]);
            msg.rate = 1.05;
            msg.pitch = 1;
            msg.volume = 1;
            msg.voice = speechSynthesis.getVoices().find(v => /en/i.test(v.lang)) || null;
            speechSynthesis.cancel();
            speechSynthesis.speak(msg);
            createToast("🎧 Nova greeted you!", "info");
        });
    };

    // ✨ NEW — Daily Challenge feature
    const initDailyChallenge = () => {
        const challengeText = select("#dailyChallenge");
        const newChallengeBtn = select("#newChallengeBtn");
        if (!challengeText || !newChallengeBtn) return;

        const challenges = [
            "Complete a 4-minute finisher after your main workout.",
            "Drink a full glass of water before every meal today.",
            "Add 10 minutes of mobility work post-session.",
            "Swap one sugary drink with lemon water.",
            "Perform 3 sets of 1-minute planks throughout the day.",
            "Take a mindful 15-minute walk before sunset.",
            "Eat protein within 30 minutes of your workout.",
            "Try nasal breathing during your warm-up jog."
        ];

        newChallengeBtn.addEventListener("click", () => {
            const challenge = challenges[Math.floor(Math.random() * challenges.length)];
            challengeText.textContent = `Challenge yourself today: ${challenge}`;
            createToast("New challenge loaded ⚡", "info");
        });
    };

    // ✨ Nova Chat Widget
    const initChatWidget = () => {
        const toggle = select("#chatToggle");
        const panel = select("#chatPanel");
        const closeBtn = select("#closeChat");
        const form = select("#chatForm");
        const input = select("#chatMessage");
        const typing = select("#chatTyping");
        const log = select("#chatLog");
        const voiceBtn = select("#voiceInputBtn");

        if (!toggle || !panel || !form) return;

        panel.removeAttribute("open");
        panel.setAttribute("aria-hidden", "true");

        const appendMessage = (role, text) => {
            const entry = doc.createElement("div");
            entry.className = `chat-message ${role}`;
            entry.textContent = text;
            log.appendChild(entry);
            log.scrollTop = log.scrollHeight;
        };

        const setTyping = (state) => typing?.classList.toggle("active", state);

        const sendMessage = async (message) => {
            appendMessage("user", message);
            setTyping(true);
            try {
                const res = await fetch("/chatbot", {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: new URLSearchParams({ message }),
                });
                const data = await res.json();
                appendMessage("coach", data.response || "Nova is thinking...");
            } catch {
                appendMessage("coach", "Connection issue — try again.");
            } finally {
                setTyping(false);
            }
        };

        const openPanel = () => {
            panel.classList.add("open");
            panel.setAttribute("aria-hidden", "false");
            toggle.setAttribute("aria-expanded", "true");
            input?.focus();
        };

        const closePanel = () => {
            panel.classList.remove("open");
            panel.setAttribute("aria-hidden", "true");
            toggle.setAttribute("aria-expanded", "false");
        };

        toggle.addEventListener("click", () => {
            panel.classList.contains("open") ? closePanel() : openPanel();
        });
        closeBtn?.addEventListener("click", closePanel);

        form.addEventListener("submit", (evt) => {
            evt.preventDefault();
            const value = input.value.trim();
            if (!value) return;
            input.value = "";
            sendMessage(value);
        });

        // 🎤 Voice Input
        voiceBtn?.addEventListener("click", () => {
            const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            if (!Recognition) {
                createToast("Voice input not supported in this browser.", "info");
                return;
            }
            const recognition = new Recognition();
            recognition.lang = "en-US";
            recognition.start();
            recognition.onresult = (evt) => {
                input.value = evt.results[0][0].transcript;
                input.focus();
            };
        });
    };

    // ✨ Small helper functions
    const initAOS = () => window.AOS && AOS.init({ duration: 700, easing: "ease-out-quart" });
    const initParticles = () => {
        const canvas = select("#particleCanvas");
        if (!canvas) return;
        const ctx = canvas.getContext("2d");
        let particles = new Array(60).fill().map(() => ({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            size: Math.random() * 2 + 0.5,
            speedX: (Math.random() - 0.5) * 0.3,
            speedY: (Math.random() - 0.5) * 0.3,
            alpha: Math.random() * 0.6 + 0.2,
        }));

        const resize = () => {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        };
        window.addEventListener("resize", resize);
        resize();

        const draw = () => {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            ctx.fillStyle = "#00f5ff";
            particles.forEach((p) => {
                ctx.globalAlpha = p.alpha;
                ctx.beginPath();
                ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
                ctx.fill();
                p.x += p.speedX;
                p.y += p.speedY;
                if (p.x < 0 || p.x > canvas.width) p.speedX *= -1;
                if (p.y < 0 || p.y > canvas.height) p.speedY *= -1;
            });
            requestAnimationFrame(draw);
        };
        draw();
    };

    // 🌟 Run all initializations
    doc.addEventListener("DOMContentLoaded", () => {
        initAOS();
        initParticles();
        initChatWidget();
        initVoiceGreeting();
        initDailyChallenge();
    });
})();
