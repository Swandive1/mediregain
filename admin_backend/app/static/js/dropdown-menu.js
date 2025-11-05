/**
 * Reusable Dropdown Menu Component
 * Usage: Call DropdownMenu.init() to initialize all dropdown menus on the page
 */
class DropdownMenu {
    static init() {
        // Initialize all dropdown menus on the page
        document.querySelectorAll('.dropdown-menu-container').forEach(container => {
            this.initializeDropdown(container);
        });
    }

    static initializeDropdown(container) {
        const trigger = container.querySelector('.dropdown-trigger');
        const menu = container.querySelector('.dropdown-menu');
        
        if (!trigger || !menu) return;
        
        // Toggle dropdown on trigger click
        trigger.addEventListener('click', (e) => {
            e.stopPropagation();
            this.toggleDropdown(menu);
        });
        
        // Close dropdown when clicking outside
        document.addEventListener('click', (e) => {
            if (!menu.contains(e.target) && !trigger.contains(e.target)) {
                this.closeDropdown(menu);
            }
        });
        
        // Close dropdown when pressing Escape
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                this.closeDropdown(menu);
            }
        });
        
        // Reposition dropdown on window resize
        window.addEventListener('resize', () => {
            if (menu.classList.contains('show')) {
                this.positionDropdown(menu);
            }
        });
    }

    static toggleDropdown(menu) {
        // Close all other dropdowns first
        document.querySelectorAll('.dropdown-menu.show').forEach(openMenu => {
            if (openMenu !== menu) {
                this.closeDropdown(openMenu);
            }
        });
        
        // Toggle current dropdown
        menu.classList.toggle('show');
        
        // Position dropdown based on available space
        if (menu.classList.contains('show')) {
            this.positionDropdown(menu);
        }
    }

    static positionDropdown(menu) {
        const container = menu.closest('.dropdown-menu-container');
        const trigger = container.querySelector('.dropdown-trigger');
        
        if (!trigger) return;
        
        // Force menu to be visible for measurement
        menu.style.visibility = 'hidden';
        menu.style.opacity = '1';
        menu.style.display = 'block';
        
        const triggerRect = trigger.getBoundingClientRect();
        const menuRect = menu.getBoundingClientRect();
        const viewportWidth = window.innerWidth;
        
        console.log('Trigger rect:', triggerRect);
        console.log('Menu rect:', menuRect);
        console.log('Viewport width:', viewportWidth);
        
        // Reset positioning
        menu.style.left = '';
        menu.style.right = '';
        menu.style.transform = '';
        
        // Check if dropdown would overflow on the right
        const wouldOverflowRight = triggerRect.right + menuRect.width > viewportWidth - 20; // 20px margin
        
        console.log('Would overflow right:', wouldOverflowRight);
        
        if (wouldOverflowRight) {
            // Position to the left - align right border with trigger right border
            menu.style.right = '0px';
            menu.style.left = 'auto';
            console.log('Positioned to left');
        } else {
            // Position to the right - align left border with trigger left border  
            menu.style.left = '0px';
            menu.style.right = 'auto';
            console.log('Positioned to right');
        }
        
        // Restore visibility
        menu.style.visibility = '';
        menu.style.opacity = '';
        menu.style.display = '';
    }

    static closeDropdown(menu) {
        menu.classList.remove('show');
    }

    static closeAllDropdowns() {
        document.querySelectorAll('.dropdown-menu.show').forEach(menu => {
            this.closeDropdown(menu);
        });
    }
}

// Auto-initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    DropdownMenu.init();
});

// Export for manual initialization if needed
window.DropdownMenu = DropdownMenu;
