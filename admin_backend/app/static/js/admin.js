// admin.js - Enhanced JavaScript for dynamic admin functionality

// API Base URL
const API_BASE = '/api';

// Utility functions
const utils = {
    // Debounce function for search inputs
    debounce: function(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    },
    
    // Escape HTML to prevent XSS
    escapeHtml: function(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    },
    
    // Format date
    formatDate: function(dateString) {
        if (!dateString) return '';
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric'
        });
    },
    
    // Get language name from code
    getLanguageName: function(langCode) {
        const languages = {
            'sv': 'Swedish',
            'dk': 'Danish', 
            'fi': 'Finnish'
        };
        return languages[langCode] || langCode.toUpperCase();
    },
    
    // Show loading indicator
    showLoading: function(element) {
        if (element) {
            element.innerHTML = '<div style="text-align: center; padding: 20px;"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="loading-spinner"><line x1="12" y1="2" x2="12" y2="6"></line><line x1="12" y1="18" x2="12" y2="22"></line><line x1="4.93" y1="4.93" x2="7.76" y2="7.76"></line><line x1="16.24" y1="16.24" x2="19.07" y2="19.07"></line><line x1="2" y1="12" x2="6" y2="12"></line><line x1="18" y1="12" x2="22" y2="12"></line><line x1="4.93" y1="19.07" x2="7.76" y2="16.24"></line><line x1="16.24" y1="7.76" x2="19.07" y2="4.93"></line></svg> Loading...</div>';
        }
    },
    
    // Hide loading indicator
    hideLoading: function(element, content) {
        if (element) {
            element.innerHTML = content;
        }
    }
};

// API functions
const api = {
    // Generic fetch function with error handling
    fetch: async function(url, options = {}) {
        try {
            const response = await fetch(url, {
                headers: {
                    'Content-Type': 'application/json',
                    ...options.headers
                },
                ...options
            });
            
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            
            return await response.json();
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    },
    
    // Products API
    products: {
        getAll: function(params = {}) {
            const queryString = new URLSearchParams(params).toString();
            return api.fetch(`${API_BASE}/products?${queryString}`);
        },
        
        getById: function(id) {
            return api.fetch(`${API_BASE}/products/${id}`);
        },
        
        getCategories: function() {
            return api.fetch(`${API_BASE}/products/categories`);
        },
        
        getStats: function() {
            return api.fetch(`${API_BASE}/products/stats`);
        },
        
        export: function() {
            return window.open(`${API_BASE}/products/export`, '_blank');
        }
    },
    
    // Dashboard API
    dashboard: {
        getStats: function() {
            return api.fetch(`${API_BASE}/dashboard/stats`);
        }
    }
};

// Table management
const tableManager = {
    // Create table row from data
    createRow: function(data, columns) {
        const row = document.createElement('tr');
        
        columns.forEach(column => {
            const cell = document.createElement('td');
            
            if (typeof column.render === 'function') {
                cell.innerHTML = column.render(data[column.key], data);
            } else {
                cell.textContent = data[column.key] || '';
            }
            
            row.appendChild(cell);
        });
        
        return row;
    },
    
    // Populate table with data
    populate: function(tableBody, data, columns) {
        tableBody.innerHTML = '';
        
        data.forEach(item => {
            const row = this.createRow(item, columns);
            tableBody.appendChild(row);
        });
    },
    
    // Add pagination controls
    addPagination: function(container, pagination, onPageChange) {
        container.innerHTML = '';
        
        const info = document.createElement('span');
        const start = (pagination.page - 1) * pagination.per_page + 1;
        const end = Math.min(pagination.page * pagination.per_page, pagination.total);
        info.textContent = `Showing ${start} to ${end} of ${pagination.total} Items`;
        container.appendChild(info);
        
        const controls = document.createElement('div');
        controls.className = 'pagination-controls';
        
        // Previous button
        if (pagination.has_prev) {
            const prevBtn = document.createElement('a');
            prevBtn.href = '#';
            prevBtn.innerHTML = '&laquo; Prev';
            prevBtn.addEventListener('click', (e) => {
                e.preventDefault();
                onPageChange(pagination.page - 1);
            });
            controls.appendChild(prevBtn);
        }
        
        // Page numbers
        const startPage = Math.max(1, pagination.page - 2);
        const endPage = Math.min(pagination.pages, pagination.page + 2);
        
        for (let i = startPage; i <= endPage; i++) {
            const pageBtn = document.createElement('a');
            pageBtn.href = '#';
            pageBtn.textContent = i;
            if (i === pagination.page) {
                pageBtn.classList.add('active');
            }
            pageBtn.addEventListener('click', (e) => {
                e.preventDefault();
                onPageChange(i);
            });
            controls.appendChild(pageBtn);
        }
        
        // Next button
        if (pagination.has_next) {
            const nextBtn = document.createElement('a');
            nextBtn.href = '#';
            nextBtn.innerHTML = 'Next &raquo;';
            nextBtn.addEventListener('click', (e) => {
                e.preventDefault();
                onPageChange(pagination.page + 1);
            });
            controls.appendChild(nextBtn);
        }
        
        container.appendChild(controls);
    }
};

// Global error handler
window.addEventListener('error', function(e) {
    console.error('Global error:', e.error);
});

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    // Initialize page
    
    // Add any global initialization code here
    console.log('Admin system initialized');
});
