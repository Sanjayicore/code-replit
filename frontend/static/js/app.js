function checkAuth() {
    const user = localStorage.getItem('user');
    
    if (!user && !window.location.pathname.includes('index.html') && window.location.pathname !== '/') {
        window.location.href = '/';
        return false;
    }
    
    if (user) {
        updateWalletDisplay();
        document.getElementById('logoutBtn').style.display = 'block';
    }
    
    return true;
}

function updateWalletDisplay() {
    const user = JSON.parse(localStorage.getItem('user'));
    if (user) {
        document.getElementById('balance').textContent = user.wallet_balance.toFixed(2);
        document.getElementById('walletBalance').style.display = 'inline-block';
    }
}

document.getElementById('logoutBtn')?.addEventListener('click', async function() {
    try {
        await fetch('/api/auth/logout', { method: 'POST' });
    } catch (error) {
        console.error('Logout error:', error);
    }
    
    localStorage.removeItem('user');
    window.location.href = '/';
});

if (window.location.pathname !== '/' && !window.location.pathname.includes('index.html')) {
    checkAuth();
}
