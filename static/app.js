const webcam = document.getElementById("webcam");
const captureBtn = document.getElementById("captureBtn");
const headImg = document.getElementById("headImg");
let capturedData = null;

// Webcam setup
navigator.mediaDevices.getUserMedia({ video: true })
  .then(stream => webcam.srcObject = stream)
  .catch(err => alert("Cannot access webcam: " + err));

// Capture
captureBtn.addEventListener("click", () => {
  const canvas = document.createElement("canvas");
  canvas.width = webcam.videoWidth;
  canvas.height = webcam.videoHeight;
  const ctx = canvas.getContext("2d");
  ctx.drawImage(webcam, 0, 0, canvas.width, canvas.height);

  canvas.toBlob(blob => {
    const formData = new FormData();
    formData.append("image", blob, "capture.jpg");

    fetch("/capture", { method: "POST", body: formData })
      .then(res => res.json())
      .then(data => {
        capturedData = data;

        if (capturedData.gender === "Man") {
          headImg.src = "/static/male_frontal_head.png";
          toggleZones("male");
          alert("Detected Male — click zones for beard, hairstyle, or glasses!");
        } else if (capturedData.gender === "Woman") {
          headImg.src = "/static/female_frontal_head.png";
          toggleZones("female");
          alert("Detected Female — click zones for face, eyes, or lips!");
        } else {
          alert("Gender unknown. Try again in better lighting.");
        }
      })
      .catch(err => console.error("Error analyzing face:", err));
  }, "image/jpeg");
});

function toggleZones(type) {
  document.querySelectorAll(".click-zone.male").forEach(z => z.style.display = type === "male" ? "block" : "none");
  document.querySelectorAll(".click-zone.female").forEach(z => z.style.display = type === "female" ? "block" : "none");
}

// FEMALE zones
document.getElementById("zoneFace").addEventListener("click", () => showInfo("FaceShape", capturedData?.face_shape));
document.getElementById("zoneEyes").addEventListener("click", () => showInfo("EyeShape", capturedData?.left_eye));
document.getElementById("zoneLips").addEventListener("click", () => showInfo("LipShape", capturedData?.lip_shape));

// MALE zones
document.getElementById("zoneBeard").addEventListener("click", () => showInfo("BeardStyles", capturedData?.face_shape));
document.getElementById("zoneHair").addEventListener("click", () => showInfo("HairstyleStyles", capturedData?.face_shape));
document.getElementById("zoneGlasses").addEventListener("click", () => showInfo("GlassesStyles", capturedData?.face_shape));

function showInfo(type, key) {
  if (!capturedData) {
    alert("Please capture first!");
    return;
  }

  const infoCard = document.getElementById("infoCard");
  const title = document.getElementById("infoTitle");
  const body = document.getElementById("infoBody");
  const img = document.getElementById("infoImage");
  const rules = capturedData.recommendations;

  title.innerText = `${type.replace("Styles", "").replace("Shape", "")} Recommendations: ${key}`;
  let html = "";

  if (rules[type] && rules[type][key]) {
    const obj = rules[type][key];
    if (obj.best) html += `<p><strong>Best:</strong> ${obj.best.join(", ")}</p>`;
    if (obj.bad) html += `<p><strong>Avoid:</strong> ${obj.bad.join(", ")}</p>`;
    for (const [k, v] of Object.entries(obj)) {
      if (typeof v === "string") html += `<p><strong>${k}:</strong> ${v}</p>`;
    }
  } else {
    html = "<p>No recommendations available.</p>";
  }

  body.innerHTML = html;
  infoCard.style.display = "flex";

  // --- Dynamically show image ---
  let typeFolder = type.toLowerCase();

  // Special case for beard style images (named by face shape)
  let imageKey;
  if (type === "BeardStyles") {
    imageKey = capturedData.face_shape.toLowerCase();
    typeFolder = "beardstyle";
  } else {
    imageKey = key ? key.toLowerCase() : "default";
  }

  const imagePath = `/static/makeup/${typeFolder}/${imageKey}.png`;

  fetch(imagePath, { method: "HEAD" })
    .then(res => {
      if (res.ok) {
        img.src = imagePath;
        img.style.display = "block";
      } else {
        img.style.display = "none";
      }
    })
    .catch(() => (img.style.display = "none"));
}
