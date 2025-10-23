/**
 * Supabase Authentication Client for AI Dream Bees
 * This script provides client-side authentication functionality
 */

class SupabaseAuth {
    constructor() {
        // These should be set from Django settings in the template
        this.supabaseUrl = window.SUPABASE_URL || '';
        this.supabaseAnonKey = window.SUPABASE_ANON_KEY || '';
        this.apiBaseUrl = window.API_BASE_URL || '/api';
        
        if (this.supabaseUrl && this.supabaseAnonKey) {
            this.supabase = supabase.createClient(this.supabaseUrl, this.supabaseAnonKey);
        }
    }

    /**
     * Sign up a new user
     */
    async signUp(email, password, userData = {}) {
        try {
            const response = await fetch(`${this.apiBaseUrl}/auth/signup/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify({
                    email: email,
                    password: password,
                    first_name: userData.first_name || '',
                    last_name: userData.last_name || ''
                })
            });

            const data = await response.json();
            return data;
        } catch (error) {
            console.error('Sign up error:', error);
            return { success: false, error: 'Network error' };
        }
    }

    /**
     * Sign in user
     */
    async signIn(email, password) {
        try {
            const response = await fetch(`${this.apiBaseUrl}/auth/signin/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify({
                    email: email,
                    password: password
                })
            });

            const data = await response.json();
            
            if (data.success && data.access_token) {
                // Store tokens in localStorage for API calls
                localStorage.setItem('supabase_access_token', data.access_token);
                localStorage.setItem('supabase_refresh_token', data.refresh_token);
            }
            
            return data;
        } catch (error) {
            console.error('Sign in error:', error);
            return { success: false, error: 'Network error' };
        }
    }

    /**
     * Sign out user
     */
    async signOut() {
        try {
            const accessToken = localStorage.getItem('supabase_access_token');
            
            if (accessToken) {
                await fetch(`${this.apiBaseUrl}/auth/signout/`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': this.getCSRFToken()
                    },
                    body: JSON.stringify({
                        access_token: accessToken
                    })
                });
            }
            
            // Clear stored tokens
            localStorage.removeItem('supabase_access_token');
            localStorage.removeItem('supabase_refresh_token');
            
            // Redirect to home page
            window.location.href = '/';
        } catch (error) {
            console.error('Sign out error:', error);
            // Still clear tokens and redirect even if API call fails
            localStorage.removeItem('supabase_access_token');
            localStorage.removeItem('supabase_refresh_token');
            window.location.href = '/';
        }
    }

    /**
     * Get current user information
     */
    async getCurrentUser() {
        try {
            const response = await fetch(`${this.apiBaseUrl}/auth/user/`, {
                method: 'GET',
                headers: {
                    'X-CSRFToken': this.getCSRFToken()
                }
            });

            const data = await response.json();
            return data;
        } catch (error) {
            console.error('Get user error:', error);
            return { success: false, error: 'Network error' };
        }
    }

    /**
     * Refresh access token
     */
    async refreshToken() {
        try {
            const refreshToken = localStorage.getItem('supabase_refresh_token');
            
            if (!refreshToken) {
                return { success: false, error: 'No refresh token available' };
            }

            const response = await fetch(`${this.apiBaseUrl}/auth/refresh/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify({
                    refresh_token: refreshToken
                })
            });

            const data = await response.json();
            
            if (data.success) {
                localStorage.setItem('supabase_access_token', data.access_token);
                localStorage.setItem('supabase_refresh_token', data.refresh_token);
            }
            
            return data;
        } catch (error) {
            console.error('Refresh token error:', error);
            return { success: false, error: 'Network error' };
        }
    }

    /**
     * Reset password
     */
    async resetPassword(email) {
        try {
            const response = await fetch(`${this.apiBaseUrl}/auth/reset-password/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify({
                    email: email
                })
            });

            const data = await response.json();
            return data;
        } catch (error) {
            console.error('Reset password error:', error);
            return { success: false, error: 'Network error' };
        }
    }

    /**
     * Update user profile
     */
    async updateProfile(userData) {
        try {
            const accessToken = localStorage.getItem('supabase_access_token');
            
            if (!accessToken) {
                return { success: false, error: 'Not authenticated' };
            }

            const response = await fetch(`${this.apiBaseUrl}/auth/update-profile/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': this.getCSRFToken()
                },
                body: JSON.stringify({
                    access_token: accessToken,
                    first_name: userData.first_name || '',
                    last_name: userData.last_name || ''
                })
            });

            const data = await response.json();
            return data;
        } catch (error) {
            console.error('Update profile error:', error);
            return { success: false, error: 'Network error' };
        }
    }

    /**
     * Make authenticated API request
     */
    async authenticatedRequest(url, options = {}) {
        const accessToken = localStorage.getItem('supabase_access_token');
        
        if (!accessToken) {
            throw new Error('Not authenticated');
        }

        const headers = {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${accessToken}`,
            'X-CSRFToken': this.getCSRFToken(),
            ...options.headers
        };

        const response = await fetch(url, {
            ...options,
            headers
        });

        // If token expired, try to refresh
        if (response.status === 401) {
            const refreshResult = await this.refreshToken();
            if (refreshResult.success) {
                // Retry the request with new token
                headers['Authorization'] = `Bearer ${localStorage.getItem('supabase_access_token')}`;
                return fetch(url, {
                    ...options,
                    headers
                });
            } else {
                // Refresh failed, redirect to login
                this.signOut();
                throw new Error('Authentication expired');
            }
        }

        return response;
    }

    /**
     * Get CSRF token from cookie
     */
    getCSRFToken() {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            const [name, value] = cookie.trim().split('=');
            if (name === 'csrftoken') {
                return value;
            }
        }
        return '';
    }

    /**
     * Check if user is authenticated
     */
    isAuthenticated() {
        return !!localStorage.getItem('supabase_access_token');
    }

    /**
     * Get stored access token
     */
    getAccessToken() {
        return localStorage.getItem('supabase_access_token');
    }
}

// Initialize global instance
window.supabaseAuth = new SupabaseAuth();

// Auto-refresh token every 50 minutes (tokens typically expire in 1 hour)
setInterval(async () => {
    if (window.supabaseAuth.isAuthenticated()) {
        await window.supabaseAuth.refreshToken();
    }
}, 50 * 60 * 1000);
