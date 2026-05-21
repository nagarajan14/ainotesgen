/**
 * app.js — Frontend logic for AI Meeting Assistant
 * Handles UI interactions, file uploads, API calls, and result rendering.
 */

document.addEventListener("DOMContentLoaded", () => {
    // ── DOM Elements ──
    const themeToggle     = document.getElementById("theme-toggle");
    const themeIcon       = themeToggle.querySelector(".theme-icon");
    const historyBtn      = document.getElementById("history-btn");
    const closeHistoryBtn = document.getElementById("close-history");

    const audioTabBtn     = document.getElementById("audio-tab-btn");
    const textTabBtn      = document.getElementById("text-tab-btn");
    const audioTab        = document.getElementById("audio-tab");
    const textTab         = document.getElementById("text-tab");

    const dropzone        = document.getElementById("dropzone");
    const audioInput      = document.getElementById("audio-input");
    const fileInfo        = document.getElementById("file-info");
    const fileName        = document.getElementById("file-name");
    const removeFileBtn   = document.getElementById("remove-file");

    const transcriptInput = document.getElementById("transcript-input");
    const meetingTitle    = document.getElementById("meeting-title");
    const processBtn      = document.getElementById("process-btn");
    const btnLabel        = processBtn.querySelector(".btn-label");
    const btnLoader       = document.getElementById("process-loader");

    const statusSection   = document.getElementById("status-section");
    const progressFill    = document.getElementById("progress-fill");
    const statusText      = document.getElementById("status-text");

    const resultsSection  = document.getElementById("results-section");
    const historySection  = document.getElementById("history-section");
    const historyList     = document.getElementById("history-list");

    let selectedFile = null;
    let activeTab = "audio";


    // ══════════════════════════════════════
    // Theme Toggle
    // ══════════════════════════════════════

    const savedTheme = localStorage.getItem("theme") || "dark";
    document.documentElement.setAttribute("data-theme", savedTheme);
    themeIcon.textContent = savedTheme === "dark" ? "🌙" : "☀️";

    themeToggle.addEventListener("click", () => {
        const current = document.documentElement.getAttribute("data-theme");
        const next = current === "dark" ? "light" : "dark";
        document.documentElement.setAttribute("data-theme", next);
        localStorage.setItem("theme", next);
        themeIcon.textContent = next === "dark" ? "🌙" : "☀️";
    });


    // ══════════════════════════════════════
    // Tab Switching
    // ══════════════════════════════════════

    audioTabBtn.addEventListener("click", () => switchTab("audio"));
    textTabBtn.addEventListener("click", () => switchTab("text"));

    function switchTab(tab) {
        activeTab = tab;
        audioTabBtn.classList.toggle("active", tab === "audio");
        textTabBtn.classList.toggle("active", tab === "text");
        audioTab.classList.toggle("active", tab === "audio");
        textTab.classList.toggle("active", tab === "text");
        updateProcessButton();
    }


    // ══════════════════════════════════════
    // File Upload / Drag & Drop
    // ══════════════════════════════════════

    dropzone.addEventListener("click", () => audioInput.click());

    dropzone.addEventListener("dragover", (e) => {
        e.preventDefault();
        dropzone.classList.add("drag-over");
    });

    dropzone.addEventListener("dragleave", () => {
        dropzone.classList.remove("drag-over");
    });

    dropzone.addEventListener("drop", (e) => {
        e.preventDefault();
        dropzone.classList.remove("drag-over");
        if (e.dataTransfer.files.length > 0) {
            handleFileSelect(e.dataTransfer.files[0]);
        }
    });

    audioInput.addEventListener("change", () => {
        if (audioInput.files.length > 0) {
            handleFileSelect(audioInput.files[0]);
        }
    });

    removeFileBtn.addEventListener("click", () => {
        selectedFile = null;
        audioInput.value = "";
        fileInfo.classList.add("hidden");
        updateProcessButton();
    });

    function handleFileSelect(file) {
        selectedFile = file;
        fileName.textContent = `🎵 ${file.name} (${(file.size / 1024 / 1024).toFixed(1)} MB)`;
        fileInfo.classList.remove("hidden");
        updateProcessButton();
    }


    // ══════════════════════════════════════
    // Process Button State
    // ══════════════════════════════════════

    transcriptInput.addEventListener("input", updateProcessButton);

    function updateProcessButton() {
        if (activeTab === "audio") {
            processBtn.disabled = !selectedFile;
        } else {
            processBtn.disabled = !transcriptInput.value.trim();
        }
    }


    // ══════════════════════════════════════
    // Process Meeting
    // ══════════════════════════════════════

    processBtn.addEventListener("click", async () => {
        if (processBtn.disabled) return;

        // Show loading state
        btnLabel.classList.add("hidden");
        btnLoader.classList.remove("hidden");
        processBtn.disabled = true;
        statusSection.classList.remove("hidden");
        resultsSection.classList.add("hidden");

        try {
            let transcript = "";

            if (activeTab === "audio") {
                // Step 1: Transcribe audio
                updateProgress(20, "🎧 Uploading audio...");
                const formData = new FormData();
                formData.append("audio", selectedFile);

                const transcribeRes = await fetch("/api/transcribe", { method: "POST", body: formData });
                const transcribeData = await transcribeRes.json();

                if (!transcribeRes.ok || !transcribeData.success) {
                    throw new Error(transcribeData.error || "Transcription failed.");
                }

                transcript = transcribeData.transcript;
                updateProgress(50, "✅ Transcription complete. Analyzing...");
            } else {
                // Direct text input
                transcript = transcriptInput.value.trim();
                updateProgress(40, "📝 Analyzing transcript...");
            }

            // Step 2: Analyze transcript
            updateProgress(60, "🧠 AI is analyzing your meeting...");
            const analyzeRes = await fetch("/api/analyze", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    transcript: transcript,
                    title: meetingTitle.value.trim() || "Untitled Meeting"
                })
            });
            const analyzeData = await analyzeRes.json();

            if (!analyzeRes.ok || !analyzeData.success) {
                throw new Error(analyzeData.error || "AI analysis failed.");
            }

            // Step 3: Display results
            updateProgress(100, "🎉 Done!");
            renderResults(transcript, analyzeData);

        } catch (err) {
            updateProgress(0, `❌ Error: ${err.message}`);
            console.error("Processing error:", err);
        } finally {
            btnLabel.classList.remove("hidden");
            btnLoader.classList.add("hidden");
            updateProcessButton();
        }
    });


    // ══════════════════════════════════════
    // Render Results
    // ══════════════════════════════════════

    function renderResults(transcript, data) {
        // Transcript
        document.getElementById("transcript-output").textContent = transcript;

        // Summary
        document.getElementById("summary-output").textContent = data.summary || "No summary available.";

        // Key Points
        const kpList = document.getElementById("keypoints-output");
        kpList.innerHTML = "";
        (data.key_points || []).forEach(point => {
            const li = document.createElement("li");
            li.textContent = point;
            kpList.appendChild(li);
        });

        // Action Items
        const tbody = document.querySelector("#actions-output tbody");
        tbody.innerHTML = "";
        (data.action_items || []).forEach((item, i) => {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td>${i + 1}</td>
                <td>${escapeHtml(item.task || "")}</td>
                <td>👤 ${escapeHtml(item.assignee || "Unassigned")}</td>
                <td>📅 ${escapeHtml(item.deadline || "Not specified")}</td>
            `;
            tbody.appendChild(tr);
        });

        // Decisions
        const decList = document.getElementById("decisions-output");
        decList.innerHTML = "";
        (data.decisions_taken || []).forEach(dec => {
            const li = document.createElement("li");
            li.textContent = dec;
            decList.appendChild(li);
        });

        resultsSection.classList.remove("hidden");

        // Smooth scroll to results
        setTimeout(() => {
            resultsSection.scrollIntoView({ behavior: "smooth", block: "start" });
        }, 300);
    }


    // ══════════════════════════════════════
    // History Panel
    // ══════════════════════════════════════

    historyBtn.addEventListener("click", async () => {
        historySection.classList.toggle("hidden");
        if (!historySection.classList.contains("hidden")) {
            await loadHistory();
        }
    });

    closeHistoryBtn.addEventListener("click", () => {
        historySection.classList.add("hidden");
    });

    async function loadHistory() {
        historyList.innerHTML = '<p style="text-align:center; color: var(--text-muted);">Loading...</p>';
        try {
            const res = await fetch("/api/history");
            const data = await res.json();

            if (!data.success || !data.meetings.length) {
                historyList.innerHTML = '<p style="text-align:center; color: var(--text-muted);">No meetings yet.</p>';
                return;
            }

            historyList.innerHTML = "";
            data.meetings.forEach(meeting => {
                const div = document.createElement("div");
                div.className = "history-item";
                div.innerHTML = `
                    <div>
                        <div class="history-title">${escapeHtml(meeting.title)}</div>
                        <div class="history-date">${new Date(meeting.created_at).toLocaleString()}</div>
                    </div>
                `;
                div.addEventListener("click", () => loadMeeting(meeting.id));
                historyList.appendChild(div);
            });
        } catch (err) {
            historyList.innerHTML = '<p style="color: var(--error);">Failed to load history.</p>';
        }
    }

    async function loadMeeting(id) {
        try {
            const res = await fetch(`/api/history/${id}`);
            const data = await res.json();
            if (data.success && data.meeting) {
                const m = data.meeting;
                renderResults(m.transcript, {
                    summary: m.summary,
                    key_points: m.key_points || [],
                    action_items: m.action_items || [],
                    decisions_taken: m.decisions || []
                });
                historySection.classList.add("hidden");
            }
        } catch (err) {
            console.error("Failed to load meeting:", err);
        }
    }


    // ══════════════════════════════════════
    // Copy to Clipboard
    // ══════════════════════════════════════

    document.querySelectorAll(".btn-copy").forEach(btn => {
        btn.addEventListener("click", () => {
            const targetId = btn.getAttribute("data-target");
            const target = document.getElementById(targetId);
            if (target) {
                navigator.clipboard.writeText(target.innerText).then(() => {
                    const original = btn.textContent;
                    btn.textContent = "✅ Copied!";
                    setTimeout(() => { btn.textContent = original; }, 1500);
                });
            }
        });
    });


    // ══════════════════════════════════════
    // Helpers
    // ══════════════════════════════════════

    function updateProgress(percent, text) {
        progressFill.style.width = `${percent}%`;
        statusText.textContent = text;
    }

    function escapeHtml(str) {
        const div = document.createElement("div");
        div.textContent = str;
        return div.innerHTML;
    }
});
