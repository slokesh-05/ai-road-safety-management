document.addEventListener("DOMContentLoaded", () => {
    const captureButton = document.getElementById("capture-location");
    const latitudeField = document.getElementById("latitude");
    const longitudeField = document.getElementById("longitude");

    if (!captureButton || !latitudeField || !longitudeField) {
        return;
    }

    captureButton.addEventListener("click", () => {
        if (!navigator.geolocation) {
            window.alert("Geolocation is not supported on this device.");
            return;
        }

        navigator.geolocation.getCurrentPosition(
            (position) => {
                latitudeField.value = position.coords.latitude.toFixed(6);
                longitudeField.value = position.coords.longitude.toFixed(6);
            },
            () => {
                window.alert("Unable to capture your current location.");
            },
        );
    });
});
