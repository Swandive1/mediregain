// main.js
document.addEventListener("DOMContentLoaded", function() {
    const loadSidebar = async () => {
        try {
            const response = await fetch('/sidebar');
            if (!response.ok) throw new Error('Sidebar not found');
            const sidebarHtml = await response.text();
            const placeholder = document.getElementById('sidebar-placeholder');
            if (placeholder) {
                placeholder.innerHTML = sidebarHtml;
                setActiveNavLink();
            }
        } catch (error) {
            console.error('Failed to load sidebar:', error);
        }
    };
    const setActiveNavLink = () => {
        const currentPage = window.location.pathname;
        const navLinks = document.querySelectorAll('.ds-sidebar__nav-link');
        navLinks.forEach(link => {
            const href = link.getAttribute('href');
            // Check for exact match or if current page starts with the href
            if (currentPage === href || (href !== '/' && currentPage.startsWith(href))) {
                link.classList.add('ds-sidebar__nav-link--active');
            }
        });
    };
    loadSidebar().then(() => {
        // Sidebar loaded
    });
});