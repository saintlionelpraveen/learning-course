/**
 * LearnCode — API Client
 * Handles all HTTP requests to the backend with JWT auth.
 */
const API_BASE = '/api';

class ApiClient {
    constructor() {
        this.token = localStorage.getItem('token');
    }

    setToken(token) {
        this.token = token;
        localStorage.setItem('token', token);
    }

    clearToken() {
        this.token = null;
        localStorage.removeItem('token');
        localStorage.removeItem('user');
    }

    getUser() {
        const u = localStorage.getItem('user');
        return u ? JSON.parse(u) : null;
    }

    setUser(user) {
        localStorage.setItem('user', JSON.stringify(user));
    }

    isLoggedIn() {
        return !!this.token;
    }

    async request(endpoint, options = {}) {
        const headers = { 'Content-Type': 'application/json', ...options.headers };
        if (this.token) headers['Authorization'] = `Bearer ${this.token}`;

        const res = await fetch(`${API_BASE}${endpoint}`, { ...options, headers });
        if (res.status === 401) {
            this.clearToken();
            window.location.href = '/login';
            return;
        }
        const data = await res.json();
        if (!res.ok) throw new Error(data.detail || 'Request failed');
        return data;
    }

    get(endpoint) { return this.request(endpoint); }
    post(endpoint, body) { return this.request(endpoint, { method: 'POST', body: JSON.stringify(body) }); }
    delete(endpoint) { return this.request(endpoint, { method: 'DELETE' }); }

    // Auth
    register(data) { return this.post('/auth/register', data); }
    login(data) { return this.post('/auth/login', data); }
    getMe() { return this.get('/auth/me'); }

    // Courses
    getCourses() { return this.get('/courses/'); }
    getCoursesWithProgress() { return this.get('/courses/with-progress'); }
    getCourse(slug) { return this.get(`/courses/${slug}`); }
    getModule(courseSlug, moduleSlug) { return this.get(`/courses/${courseSlug}/modules/${moduleSlug}`); }
    getLesson(courseSlug, moduleSlug, lessonSlug) { return this.get(`/courses/${courseSlug}/modules/${moduleSlug}/lessons/${lessonSlug}`); }

    // Quizzes
    getQuiz(lessonId) { return this.get(`/quizzes/lesson/${lessonId}`); }
    submitQuiz(quizId, answers, timeTaken) { return this.post(`/quizzes/${quizId}/submit`, { answers, time_taken_seconds: timeTaken }); }

    // Progress
    completeLesson(lessonId, code) { return this.post('/progress/complete', { lesson_id: lessonId, code_saved: code }); }
    getDashboard() { return this.get('/progress/dashboard'); }
    getAchievements() { return this.get('/progress/achievements'); }
    getLeaderboard() { return this.get('/progress/leaderboard'); }

    // Playground
    runPython(code) { return this.post('/playground/run', { code, language: 'python' }); }

    // Admin
    getAdminStats() { return this.get('/admin/stats'); }
    getAdminUsers() { return this.get('/admin/users'); }
}

const api = new ApiClient();
