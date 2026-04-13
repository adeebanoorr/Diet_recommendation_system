const API_URL = 'http://localhost:8000';
let token = localStorage.getItem('diet_token');

// Elements
const authView = document.getElementById('authView');
const dashboardView = document.getElementById('dashboardView');
const userControls = document.getElementById('userControls');
const loginFormCard = document.getElementById('loginFormCard');
const signupFormCard = document.getElementById('signupFormCard');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    if (token) {
        showDashboard();
    }
});

// Auth Persistence
function saveToken(t) {
    token = t;
    localStorage.setItem('diet_token', t);
}

function logout() {
    localStorage.removeItem('diet_token');
    token = null;
    location.reload();
}

// UI Toggles
function toggleAuth() {
    if (loginFormCard.style.display === 'none') {
        loginFormCard.style.display = 'block';
        signupFormCard.style.display = 'none';
    } else {
        loginFormCard.style.display = 'none';
        signupFormCard.style.display = 'block';
    }
}

async function showDashboard() {
    authView.classList.remove('active');
    dashboardView.classList.add('active');
    userControls.style.display = 'flex';
    
    await loadProfile();
    await loadHistory();
}

// --- API Calls ---

// Register
document.getElementById('signupForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const username = document.getElementById('signupUsername').value;
    const email = document.getElementById('signupEmail').value;
    const password = document.getElementById('signupPassword').value;

    try {
        const res = await fetch(`${API_URL}/auth/signup`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, email, password })
        });
        const data = await res.json();
        if (res.ok) {
            alert('Account created! Please login.');
            toggleAuth();
        } else {
            alert(data.detail);
        }
    } catch (err) {
        console.error(err);
    }
});

// Login
document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData();
    formData.append('username', document.getElementById('loginUsername').value);
    formData.append('password', document.getElementById('loginPassword').value);

    try {
        const res = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            body: formData
        });
        const data = await res.json();
        if (res.ok) {
            saveToken(data.access_token);
            showDashboard();
        } else {
            alert(data.detail);
        }
    } catch (err) {
        console.error(err);
    }
});

// Profile Load
async function loadProfile() {
    try {
        const res = await fetch(`${API_URL}/profile`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        const data = await res.json();
        if (res.ok && data) {
            document.getElementById('age').value = data.age || '';
            document.getElementById('gender').value = data.gender || 'Male';
            document.getElementById('weight_kg').value = data.weight_kg || '';
            document.getElementById('height_cm').value = data.height_cm || '';
            document.getElementById('disease_type').value = data.disease_type || 'None';
            document.getElementById('activity_level').value = data.activity_level || 'Moderate';
        }
    } catch (err) {
        console.error(err);
    }
}

// Profile Save
document.getElementById('profileForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const metrics = {
        age: parseInt(document.getElementById('age').value),
        gender: document.getElementById('gender').value,
        weight_kg: parseFloat(document.getElementById('weight_kg').value),
        height_cm: parseFloat(document.getElementById('height_cm').value),
        disease_type: document.getElementById('disease_type').value,
        activity_level: document.getElementById('activity_level').value,
        bmi: (parseFloat(document.getElementById('weight_kg').value) / Math.pow(parseFloat(document.getElementById('height_cm').value) / 100, 2)).toFixed(1)
    };

    try {
        const res = await fetch(`${API_URL}/profile`, {
            method: 'POST',
            headers: { 
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${token}`
            },
            body: JSON.stringify(metrics)
        });
        if (res.ok) {
            alert('Profile updated!');
        }
    } catch (err) {
        console.error(err);
    }
});

// Recommendation
document.getElementById('getRecBtn').addEventListener('click', async () => {
    const btn = document.getElementById('getRecBtn');
    btn.innerText = 'Calculating...';
    btn.disabled = true;

    try {
        const res = await fetch(`${API_URL}/recommend`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        const data = await res.json();
        if (res.ok) {
            displayRecommendation(data);
            await loadHistory();
        } else {
            alert(data.detail);
        }
    } catch (err) {
        console.error(err);
    } finally {
        btn.innerText = 'Generate New Diet Plan';
        btn.disabled = false;
    }
});

function displayRecommendation(data) {
    document.getElementById('emptyResult').style.display = 'none';
    document.getElementById('recommendationContent').style.display = 'block';
    
    document.getElementById('dietTypeTitle').innerText = data.diet_type + " Diet";
    document.getElementById('dietDesc').innerText = data.plan.description;
    
    const mealsList = document.getElementById('mealsList');
    mealsList.innerHTML = '';
    
    for (const [meal, desc] of Object.entries(data.plan.meals)) {
        const div = document.createElement('div');
        div.className = 'meal-card';
        div.innerHTML = `<h4>${meal}</h4><p style="font-size: 0.95rem;">${desc}</p>`;
        mealsList.appendChild(div);
    }
    
    const tipsList = document.getElementById('tipsList');
    tipsList.innerHTML = '';
    data.plan.tips.forEach(tip => {
        const li = document.createElement('li');
        li.innerText = tip;
        tipsList.appendChild(li);
    });
}

async function loadHistory() {
    try {
        const res = await fetch(`${API_URL}/history`, {
            headers: { 'Authorization': `Bearer ${token}` }
        });
        const data = await res.json();
        const historyTable = document.getElementById('historyTable');
        historyTable.innerHTML = '';
        
        if (data.length === 0) {
            historyTable.innerHTML = '<p style="color: var(--text-muted);">No history found.</p>';
            return;
        }
        
        data.forEach(item => {
            const date = new Date(item.created_at).toLocaleDateString();
            const div = document.createElement('div');
            div.style.display = 'flex';
            div.style.justifyContent = 'space-between';
            div.style.padding = '0.75rem';
            div.style.borderBottom = '1px solid var(--glass-border)';
            div.innerHTML = `
                <span>${item.diet_type}</span>
                <span style="color: var(--text-muted); font-size: 0.8rem;">${date}</span>
            `;
            historyTable.appendChild(div);
        });
    } catch (err) {
        console.error(err);
    }
}
