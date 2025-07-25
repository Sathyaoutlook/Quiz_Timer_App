function updateTimer() {
    fetch('/api/timer')
        .then(response => response.json())
        .then(data => {
            const bar = document.getElementById('progressBar');
            const percent = (data.remaining / 60) * 100;
            bar.style.width = percent + '%';
            bar.textContent = data.remaining + 's';
            if (data.remaining === 0) {
                document.getElementById('quizForm').querySelectorAll('input, button').forEach(e => e.disabled = true);
            }
        });
}
updateTimer();
setInterval(updateTimer, 1000);