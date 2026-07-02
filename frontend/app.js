// app.js
// Handles all frontend logic:
//   - Star rating interaction
//   - Form validation
//   - Submitting feedback via POST /feedback
//   - Loading and rendering all feedback via GET /feedback

const API_BASE = "http://127.0.0.1:8000";

// ── DOM References ──────────────────────────────────────────────────────────
const form        = document.getElementById("feedback-form");
const nameInput   = document.getElementById("student_name");
const courseInput = document.getElementById("course");
const ratingInput = document.getElementById("rating");
const commentsInput = document.getElementById("comments");
const stars       = document.querySelectorAll(".star");
const formAlert   = document.getElementById("form-alert");
const submitBtn   = document.getElementById("submit-btn");
const btnText     = document.getElementById("btn-text");
const btnSpinner  = document.getElementById("btn-spinner");
const feedbackList  = document.getElementById("feedback-list");
const feedbackCount = document.getElementById("feedback-count");

// ── Star Rating ─────────────────────────────────────────────────────────────

stars.forEach((star) => {
  // Highlight stars up to the hovered one
  star.addEventListener("mouseover", () => {
    const hoverValue = parseInt(star.dataset.value);
    stars.forEach((s) => {
      s.classList.toggle("hovered", parseInt(s.dataset.value) <= hoverValue);
    });
  });

  // Remove hover highlight when leaving the group
  star.addEventListener("mouseleave", () => {
    stars.forEach((s) => s.classList.remove("hovered"));
  });

  // Set the selected rating on click
  star.addEventListener("click", () => {
    const selectedValue = parseInt(star.dataset.value);
    ratingInput.value = selectedValue;
    stars.forEach((s) => {
      s.classList.toggle("selected", parseInt(s.dataset.value) <= selectedValue);
    });
    clearError("err-rating");
  });
});

// Remove hover state when the mouse leaves the entire star group
document.getElementById("star-group").addEventListener("mouseleave", () => {
  stars.forEach((s) => s.classList.remove("hovered"));
});

// ── Form Validation ──────────────────────────────────────────────────────────

function showError(id, message) {
  const el = document.getElementById(id);
  if (el) el.textContent = message;
}

function clearError(id) {
  const el = document.getElementById(id);
  if (el) el.textContent = "";
}

function validateForm() {
  let valid = true;

  if (!nameInput.value.trim()) {
    showError("err-name", "Student name is required.");
    nameInput.classList.add("invalid");
    valid = false;
  } else {
    clearError("err-name");
    nameInput.classList.remove("invalid");
  }

  if (!courseInput.value.trim()) {
    showError("err-course", "Course name is required.");
    courseInput.classList.add("invalid");
    valid = false;
  } else {
    clearError("err-course");
    courseInput.classList.remove("invalid");
  }

  if (!ratingInput.value) {
    showError("err-rating", "Please select a rating.");
    valid = false;
  } else {
    clearError("err-rating");
  }

  return valid;
}

// ── Alert Banner ─────────────────────────────────────────────────────────────

function showAlert(message, type = "success") {
  formAlert.textContent = message;
  formAlert.className = `alert ${type}`;
  formAlert.classList.remove("hidden");
  // Auto-hide after 4 seconds
  setTimeout(() => formAlert.classList.add("hidden"), 4000);
}

// ── Loading State ─────────────────────────────────────────────────────────────

function setLoading(isLoading) {
  submitBtn.disabled = isLoading;
  btnText.textContent = isLoading ? "Submitting..." : "Submit Feedback";
  btnSpinner.classList.toggle("hidden", !isLoading);
}

// ── Submit Form ───────────────────────────────────────────────────────────────

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  if (!validateForm()) return;

  const payload = {
    student_name: nameInput.value.trim(),
    course:       courseInput.value.trim(),
    rating:       parseInt(ratingInput.value),
    comments:     commentsInput.value.trim() || null,
  };

  setLoading(true);

  try {
    const response = await fetch(`${API_BASE}/feedback/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      const err = await response.json();
      throw new Error(err.detail || "Failed to submit feedback.");
    }

    showAlert("Feedback submitted successfully!");
    resetForm();
    await loadFeedback(); // Refresh the list

  } catch (error) {
    showAlert(error.message || "Something went wrong. Please try again.", "error");
  } finally {
    setLoading(false);
  }
});

// ── Reset Form ────────────────────────────────────────────────────────────────

function resetForm() {
  form.reset();
  ratingInput.value = "";
  stars.forEach((s) => s.classList.remove("selected", "hovered"));
  ["err-name", "err-course", "err-rating"].forEach(clearError);
  [nameInput, courseInput].forEach((el) => el.classList.remove("invalid"));
}

// ── Render Feedback List ──────────────────────────────────────────────────────

function renderStars(rating) {
  return Array.from({ length: 5 }, (_, i) =>
    `<span style="color: ${i < rating ? "#f6ad55" : "#cbd5e0"}">&#9733;</span>`
  ).join("");
}

function formatDate(isoString) {
  const date = new Date(isoString);
  return date.toLocaleDateString("en-US", {
    year: "numeric", month: "short", day: "numeric",
    hour: "2-digit", minute: "2-digit",
  });
}

function renderFeedbackCard(feedback) {
  return `
    <div class="feedback-card">
      <div class="feedback-top">
        <div>
          <div class="feedback-name">${escapeHtml(feedback.student_name)}</div>
          <div class="feedback-course">${escapeHtml(feedback.course)}</div>
        </div>
        <div class="feedback-stars" aria-label="${feedback.rating} out of 5 stars">
          ${renderStars(feedback.rating)}
        </div>
      </div>
      ${feedback.comments
        ? `<div class="feedback-comments">${escapeHtml(feedback.comments)}</div>`
        : ""}
      <div class="feedback-date">${formatDate(feedback.created_at)}</div>
    </div>
  `;
}

// Prevent XSS by escaping any HTML characters in user input before rendering
function escapeHtml(str) {
  const div = document.createElement("div");
  div.appendChild(document.createTextNode(str));
  return div.innerHTML;
}

// ── Load All Feedback ─────────────────────────────────────────────────────────

async function loadFeedback() {
  try {
    const response = await fetch(`${API_BASE}/feedback/`);

    if (!response.ok) throw new Error("Failed to load feedback.");

    const entries = await response.json();

    feedbackCount.textContent = `${entries.length} ${entries.length === 1 ? "entry" : "entries"}`;

    if (entries.length === 0) {
      feedbackList.innerHTML = `<p class="empty-state">No feedback submitted yet. Be the first!</p>`;
      return;
    }

    feedbackList.innerHTML = entries.map(renderFeedbackCard).join("");

  } catch (error) {
    feedbackList.innerHTML = `<p class="empty-state" style="color:#e53e3e;">
      Could not load feedback. Make sure the backend server is running.
    </p>`;
  }
}

// ── Init ──────────────────────────────────────────────────────────────────────

loadFeedback();
