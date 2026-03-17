// ==========================================
// script.js (FINAL WORKING VERSION)
// ==========================================

const API = "http://127.0.0.1:5000/medicine";

// ✅ TEXT SEARCH
function sendText() {
    const medicine = document.getElementById("medicine").value;

    if (!medicine) {
        alert("Enter medicine name");
        return;
    }

    fetch(API, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ medicine: medicine })
    })
    .then(response => response.json())
    .then(data => {
        console.log("TEXT RESPONSE:", data);
        document.getElementById("result").innerText =
            data.response || data.error;
    })
    .catch(error => {
        console.error("Error:", error);
    });
}


// ✅ IMAGE UPLOAD
function sendImage() {
    const fileInput = document.getElementById("image");

    if (!fileInput.files.length) {
        alert("Please select an image");
        return;
    }

    const formData = new FormData();
    formData.append("image", fileInput.files[0]);

    fetch(API, {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        console.log("IMAGE RESPONSE:", data);

        document.getElementById("result").innerText =
            data.response || data.error;
    })
    .catch(error => {
        console.error("Error:", error);
    });
}