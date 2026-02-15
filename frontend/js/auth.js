/**
 * Auth page logic — login & register forms.
 */
document.addEventListener('DOMContentLoaded', () => {
    if (api.isLoggedIn()) { window.location.href = '/dashboard'; return; }

    const form = document.getElementById('authForm');
    if (!form) return;

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const btn = form.querySelector('button[type="submit"]');
        const errorEl = document.getElementById('authError');
        btn.disabled = true;
        btn.textContent = 'Please wait...';
        if (errorEl) errorEl.textContent = '';

        try {
            const isRegister = form.dataset.mode === 'register';
            let result;
            if (isRegister) {
                const password = form.password.value;
                const confirm = form.confirmPassword?.value;
                if (password !== confirm) throw new Error('Passwords do not match');
                if (password.length < 6) throw new Error('Password must be at least 6 characters');
                result = await api.register({
                    username: form.username.value,
                    email: form.email.value,
                    password: password,
                    full_name: form.fullName?.value || null,
                });
            } else {
                result = await api.login({ email: form.email.value, password: form.password.value });
            }
            api.setToken(result.access_token);
            api.setUser(result.user);
            showToast('Welcome! Redirecting...', 'success');
            setTimeout(() => window.location.href = '/dashboard', 800);
        } catch (err) {
            if (errorEl) errorEl.textContent = err.message;
            showToast(err.message, 'error');
        } finally {
            btn.disabled = false;
            btn.textContent = isRegister ? 'Create Account' : 'Sign In';
        }
    });
});

function showToast(msg, type = 'info') {
    let container = document.querySelector('.toast-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'toast-container';
        document.body.appendChild(container);
    }
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.textContent = msg;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 3500);
}

// Global toast
window.showToast = showToast;
