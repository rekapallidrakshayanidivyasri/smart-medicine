function checkReminders() {
    fetch("/api/medicines")
        .then(response => response.json())
        .then(data => {
            let now = new Date();
            let currentTime = now.getHours().toString().padStart(2, "0") + ":" +
                              now.getMinutes().toString().padStart(2, "0");

            data.forEach(med => {
                if (med[2] === currentTime) {
                    // 🔔 Browser notification (mobile friendly)
                    if ("Notification" in window && Notification.permission === "granted") {
                        new Notification("⏰ Medicine Reminder", { body: "Take " + med[1] });
                    }

                    // 🔊 Voice reminder
                    let speech = new SpeechSynthesisUtterance("Time to take your medicine " + med[1]);
                    window.speechSynthesis.speak(speech);

                    // Fallback alert (if notifications blocked)
                    alert("⏰ Time to take your medicine: " + med[1]);
                }
            });
        });
}

// Ask for notification permission
if ("Notification" in window && Notification.permission !== "granted") {
    Notification.requestPermission();
}

setInterval(checkReminders, 60000); // check every minute