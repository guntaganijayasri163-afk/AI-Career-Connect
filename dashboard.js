/* ============================================
   AI Career Connect — Dynamic Dashboard Charts
   ============================================ */

document.addEventListener('DOMContentLoaded', function() {
    loadDashboardData();
});

async function loadDashboardData() {
    try {
        const response = await fetch('/dashboard/stats');
        const data = await response.json();

        if (!data.success) return;

        const stats = data.stats;

        // Update Counter Cards
        document.getElementById('totalConversations').textContent = stats.total_conversations;
        document.getElementById('totalMessages').textContent = stats.total_messages;
        document.getElementById('resumeCount').textContent = stats.feature_usage.resume;
        document.getElementById('interviewCount').textContent = stats.feature_usage.interview;

        // Render Charts
        renderFeatureChart(stats.feature_usage);
        renderResumeScoreChart(stats.resume_scores);

        // Render Recent Activity
        renderRecentActivity(stats.recent_activity);

    } catch (err) {
        console.error('Failed to load dashboard data:', err);
    }
}

function renderFeatureChart(usage) {
    const ctx = document.getElementById('featureChart');
    if (!ctx) return;

    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['AI Chat', 'Interview Prep', 'Career Roadmap', 'Resume Analyzer'],
            datasets: [{
                data: [usage.chat, usage.interview, usage.roadmap, usage.resume],
                backgroundColor: ['#818cf8', '#fb923c', '#34d399', '#60a5fa'],
                borderWidth: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: { color: '#a0a0c0', font: { family: 'Inter' } }
                }
            }
        }
    });
}

function renderResumeScoreChart(scores) {
    const ctx = document.getElementById('resumeScoreChart');
    if (!ctx) return;

    const labels = scores.length ? scores.map(s => s.filename.substring(0, 15)) : ['No Resumes'];
    const dataValues = scores.length ? scores.map(s => s.score) : [0];

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [{
                label: 'Score / 100',
                data: dataValues,
                backgroundColor: '#34d399',
                borderRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100,
                    grid: { color: 'rgba(255,255,255,0.05)' },
                    ticks: { color: '#a0a0c0' }
                },
                x: {
                    grid: { display: false },
                    ticks: { color: '#a0a0c0' }
                }
            },
            plugins: {
                legend: { display: false }
            }
        }
    });
}

function renderRecentActivity(activityList) {
    const container = document.getElementById('activityList');
    if (!container) return;

    if (!activityList.length) return; // Keep default empty state

    container.innerHTML = activityList.map(item => `
        <div class="activity-item">
            <i class="fas ${getFeatureIcon(item.feature)}"></i>
            <span class="activity-title">${item.title}</span>
            <span class="activity-time">${formatDate(item.updated_at)}</span>
        </div>
    `).join('');
}

function getFeatureIcon(feature) {
    switch (feature) {
        case 'chat': return 'fa-comments';
        case 'interview': return 'fa-user-tie';
        case 'roadmap': return 'fa-road';
        case 'resume': return 'fa-file-alt';
        default: return 'fa-bell';
    }
}

function formatDate(isoString) {
    if (!isoString) return '';
    const date = new Date(isoString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}
