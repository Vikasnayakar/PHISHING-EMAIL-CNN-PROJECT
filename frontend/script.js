async function initiateDeepScan() {
    const text = document.getElementById('emailText').value;
    if (!text.trim()) return alert("Analysis failed: No input data found.");

    const btn = document.getElementById('scanBtn');
    const laser = document.getElementById('scanLaser');
    const tStart = performance.now();

    btn.innerText = "Processing Neural Vectors...";
    btn.disabled = true;
    laser.classList.remove('hidden');

    try {
        const response = await fetch('http://127.0.0.1:8000/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });
        const data = await response.json();
        const tEnd = performance.now();
        renderResults(data, (tEnd - tStart).toFixed(0));
    } catch (err) {
        alert("System Error: AI Backend unreachable.");
    } finally {
        btn.innerText = "Analyze Neural Signatures";
        btn.disabled = false;
        laser.classList.add('hidden');
    }
}

function renderResults(data, latency) {
    const panel = document.getElementById('resultPanel');
    panel.classList.remove('hidden');

    const prob = (data.confidence_score * 100).toFixed(2);
    document.getElementById('percent').innerText = prob + "%";
    document.getElementById('latency').innerText = latency + "ms";
    document.getElementById('confLevel').innerText = Math.floor(prob) + "/100";

    const fill = document.getElementById('riskFill');
    const verdict = document.getElementById('verdict');
    fill.style.width = prob + "%";

    if (data.is_phishing) {
        verdict.innerText = "PHISHING DETECTED";
        verdict.style.color = "#ef4444";
        fill.style.backgroundColor = "#ef4444";
        document.getElementById('reasoning').innerText = "Pattern match found for fraudulent intent and manipulative syntax.";
        document.getElementById('action').innerText = "CRITICAL: Block sender and delete message. Potential data harvest.";
    } else {
        verdict.innerText = "LEGITIMATE";
        verdict.style.color = "#10b981";
        fill.style.backgroundColor = "#10b981";
        document.getElementById('reasoning').innerText = "Syntactic structure aligns with safe communication datasets.";
        document.getElementById('action').innerText = "SAFE: No malicious signatures found. Standard caution advised.";
    }

    logToSidebar(verdict.innerText, prob);
}

function updateLiveStats() {
    const txt = document.getElementById('emailText').value;
    document.getElementById('charCount').innerText = `${txt.length} chars`;
    document.getElementById('wordCount').innerText = `${txt.trim() ? txt.trim().split(/\s+/).length : 0} words`;
}

function resetDashboard() {
    document.getElementById('emailText').value = "";
    document.getElementById('resultPanel').classList.add('hidden');
    updateLiveStats();
}

function logToSidebar(v, s) {
    const hist = document.getElementById('scanHistory');
    const div = document.createElement('div');
    div.className = "history-item";
    div.innerText = `${v} (${s}%)`;
    hist.prepend(div);
}

function copyResult() {
    const report = `SHIELD REPORT: ${document.getElementById('verdict').innerText} | Threat: ${document.getElementById('percent').innerText}`;
    navigator.clipboard.writeText(report);
    alert("Security Report Copied!");
}

function clearHistory() { document.getElementById('scanHistory').innerHTML = ""; }