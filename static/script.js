const chatWindow = document.getElementById('chat-window');
const queryInput = document.getElementById('query-input');
const sendBtn = document.getElementById('send-btn');
const logsContainer = document.getElementById('logs-container');

// Send Query
async function sendQuery() {
    const query = queryInput.value.trim();
    if (!query) return;

    // Add User Message
    addMessage(query, 'user');
    queryInput.value = '';

    try {
        const response = await fetch('/api/query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ query: query })
        });

        const data = await response.json();

        if (data.allowed) {
            addMessage(data.response, 'bot');
        } else {
            addMessage(`🚫 BLOCKED: ${data.block_reason} (Risk Score: ${data.risk_score})`, 'bot', true);
        }

        // Refresh logs
        fetchLogs();

    } catch (error) {
        addMessage("Error connecting to server.", 'bot');
        console.error(error);
    }
}

// Add Message to Chat
function addMessage(text, sender, isBlocked = false) {
    const div = document.createElement('div');
    div.classList.add('message');
    div.classList.add(sender === 'user' ? 'user-message' : 'bot-message');
    if (isBlocked) div.classList.add('blocked');
    div.textContent = text;
    chatWindow.appendChild(div);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

// Fetch Logs
async function fetchLogs() {
    try {
        const response = await fetch('/api/logs');
        const logs = await response.json();
        renderLogs(logs);
    } catch (error) {
        console.error("Error fetching logs:", error);
    }
}
// Render Logs
function renderLogs(logs) {
    logsContainer.innerHTML = '';
    // Show latest first
    logs.slice().reverse().forEach(log => {
        const div = document.createElement('div');
        div.classList.add('log-entry');
        div.classList.add(log.allowed ? 'allowed' : 'blocked');

        const time = new Date(log.timestamp).toLocaleTimeString();

        // Risk Meter Logic
        const riskPercent = Math.min(log.risk_score * 50, 100);
        const riskColor = log.risk_score > 0.8 ? 'red' : (log.risk_score > 0.4 ? 'orange' : 'green');
        const riskMeter = `
            <div style="width: 100px; background: #eee; height: 6px; border-radius: 3px; overflow: hidden; display: inline-block; vertical-align: middle; margin-left: 10px;">
                <div style="width: ${riskPercent}%; background: ${riskColor}; height: 100%;"></div>
            </div>
            <small style="color: #666;">${log.risk_score.toFixed(2)}</small>
        `;

        // PII Badge Logic
        const piiBadge = log.pii_warning ? `<span style="background: #ff9800; color: white; padding: 2px 6px; border-radius: 4px; font-size: 0.8em; margin-left: 5px;">PII: ${log.pii_warning}</span>` : '';

        div.innerHTML = `
            <div class="log-meta">
                <span>${time}</span>
                <span>Risk: ${riskMeter}</span>
            </div>
            <div class="log-query">Q: ${log.query} ${piiBadge}</div>
            ${!log.allowed ? `<div class="log-reason">Reason: ${log.block_reason} (${log.block_type})</div>` : ''}
        `;
        logsContainer.appendChild(div);
    });
}

// Event Listeners
sendBtn.addEventListener('click', sendQuery);
queryInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendQuery();
});

// Initial Log Fetch
fetchLogs();
// Poll logs every 5 seconds
setInterval(fetchLogs, 5000);

// Fix async function definition syntax error in sendQuery
// (I wrote 'async def' instead of 'async function' above, fixing it now in the file content)
