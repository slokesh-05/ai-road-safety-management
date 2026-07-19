document.addEventListener("DOMContentLoaded", () => {
    const alerts = document.querySelectorAll(".alert");
    alerts.forEach((alert) => {
        window.setTimeout(() => {
            if (alert.classList.contains("show")) {
                alert.classList.remove("show");
            }
        }, 4500);
    });
});
