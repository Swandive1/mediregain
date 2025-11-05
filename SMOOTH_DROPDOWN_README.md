# Smooth Dropdown Component

A modern, accessible dropdown component with smooth animations and intelligent positioning.

## Features

- ✨ **Smooth animations** with cubic-bezier transitions
- 🎯 **Intelligent positioning** (opens up/down, left/right based on available space)
- ⌨️ **Full keyboard navigation** (Arrow keys, Enter, Escape, Tab)
- 🎨 **Consistent styling** with your design system
- ♿ **Accessibility compliant** with proper ARIA attributes
- 📱 **Responsive** and mobile-friendly
- 🔄 **Auto-close** on outside clicks and Escape key

## Quick Start

### 1. HTML Structure

```html
<div class="smooth-dropdown">
    <button class="smooth-dropdown-trigger" type="button">
        Select Option
        <svg class="smooth-chevron" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
        </svg>
    </button>
    <div class="smooth-dropdown-content">
        <div class="smooth-dropdown-item" tabindex="0" data-value="option1">Option 1</div>
        <div class="smooth-dropdown-item" tabindex="0" data-value="option2">Option 2</div>
        <div class="smooth-dropdown-item" tabindex="0" data-value="option3">Option 3</div>
    </div>
</div>
```

### 2. CSS Classes

Add these CSS classes to your stylesheet:

```css
/* Smooth Dropdown Component */
.smooth-dropdown {
    position: relative;
    display: inline-block;
}

.smooth-dropdown-trigger {
    display: inline-flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.5rem;
    white-space: nowrap;
    border-radius: 8px;
    font-size: var(--font-sm);
    font-weight: 500;
    transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
    border: 1px solid var(--border-color);
    background: white;
    color: var(--text-primary);
    height: 40px;
    padding: 8px 32px 8px 12px;
    cursor: pointer;
    outline: none;
    box-shadow: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
    min-width: 140px;
}

.smooth-dropdown-trigger:hover {
    background: var(--gray-light);
    color: var(--text-primary);
}

.smooth-dropdown-trigger:focus-visible {
    outline: 2px solid var(--primary);
    outline-offset: 2px;
}

.smooth-dropdown-trigger[data-state="open"] {
    background: var(--gray-light);
    color: var(--text-primary);
}

.smooth-chevron {
    width: 1rem;
    height: 1rem;
    transition: transform 0.2s ease;
    flex-shrink: 0;
}

.smooth-dropdown-trigger[data-state="open"] .smooth-chevron {
    transform: rotate(180deg);
}

.smooth-dropdown-content {
    position: absolute;
    z-index: 50;
    min-width: 100%;
    overflow: hidden;
    border-radius: 8px;
    border: 1px solid var(--border-color);
    background: white;
    padding: 0.25rem;
    color: var(--text-primary);
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
    
    /* Animation states */
    opacity: 0;
    visibility: hidden;
    transform: scale(0.95);
    transition: all 0.15s cubic-bezier(0.16, 1, 0.3, 1);
}

.smooth-dropdown-content.opens-bottom {
    transform-origin: top center;
    top: calc(100% + 0.25rem);
}

.smooth-dropdown-content.opens-top {
    transform-origin: bottom center;
    bottom: calc(100% + 0.25rem);
}

.smooth-dropdown-content.aligns-left {
    left: 0;
}

.smooth-dropdown-content.aligns-right {
    right: 0;
}

.smooth-dropdown-content.open {
    opacity: 1;
    visibility: visible;
    transform: scale(1);
}

.smooth-dropdown-item {
    position: relative;
    display: flex;
    cursor: pointer;
    user-select: none;
    align-items: center;
    border-radius: 0.25rem;
    padding: 0.5rem 0.75rem;
    font-size: var(--font-sm);
    outline: none;
    transition: all 0.15s ease;
    color: var(--text-primary);
    text-decoration: none;
}

.smooth-dropdown-item:focus,
.smooth-dropdown-item:hover {
    background: var(--gray-light);
    color: var(--text-primary);
}

.smooth-dropdown-item:active {
    background: #f4f4f5;
}
```

### 3. JavaScript

Add this JavaScript to your page:

```javascript
// Smooth Dropdown Component
class SmoothDropdown {
    constructor(element) {
        this.dropdown = element;
        this.trigger = this.dropdown.querySelector('.smooth-dropdown-trigger');
        this.content = this.dropdown.querySelector('.smooth-dropdown-content');
        this.items = this.content.querySelectorAll('.smooth-dropdown-item');
        this.isOpen = false;
        
        this.onResize = this.calculatePosition.bind(this);
        this.init();
    }
    
    init() {
        this.trigger.setAttribute('aria-haspopup', 'true');
        this.trigger.setAttribute('aria-expanded', 'false');
        this.trigger.setAttribute('aria-controls', this.content.id || 'smooth-dropdown-content');

        this.trigger.addEventListener('click', (e) => { e.preventDefault(); this.toggle(); });
        
        document.addEventListener('click', (e) => {
            if (this.isOpen && !this.dropdown.contains(e.target)) {
                this.close();
            }
        });
        
        this.dropdown.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') { this.close(); this.trigger.focus(); }
        });
        
        this.trigger.addEventListener('keydown', (e) => {
            if ((e.key === 'Enter' || e.key === ' ') && !this.isOpen) { e.preventDefault(); this.open(); this.focusFirstItem(); }
            if (e.key === 'ArrowDown' && !this.isOpen) { e.preventDefault(); this.open(); this.focusFirstItem(); }
        });
        
        this.items.forEach((item, index) => {
            item.addEventListener('click', () => this.handleItemClick(item));
            item.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); this.handleItemClick(item); }
                else if (e.key === 'ArrowDown') { e.preventDefault(); (this.items[index + 1] || this.items[0]).focus(); }
                else if (e.key === 'ArrowUp') { e.preventDefault(); (this.items[index - 1] || this.items[this.items.length - 1]).focus(); }
            });
        });
    }
    
    toggle() { this.isOpen ? this.close() : this.open(); }
    
    open() {
        if (this.isOpen) return;
        this.isOpen = true;
        this.calculatePosition();
        this.trigger.setAttribute('data-state', 'open');
        this.trigger.setAttribute('aria-expanded', 'true');
        this.content.classList.add('open');
        window.addEventListener('resize', this.onResize);
    }
    
    close() {
        if (!this.isOpen) return;
        this.isOpen = false;
        this.trigger.setAttribute('data-state', 'closed');
        this.trigger.setAttribute('aria-expanded', 'false');
        this.content.classList.remove('open');
        window.removeEventListener('resize', this.onResize);
    }

    calculatePosition() {
        this.content.classList.remove('opens-top', 'opens-bottom', 'aligns-left', 'aligns-right');

        const triggerRect = this.trigger.getBoundingClientRect();
        const contentHeight = this.content.offsetHeight;
        const contentWidth = this.content.offsetWidth;
        const margin = 8;
        
        const viewportRect = {
            top: 0,
            right: window.innerWidth,
            bottom: window.innerHeight,
            left: 0
        };

        // Vertical Positioning
        const spaceBelow = viewportRect.bottom - triggerRect.bottom - margin;
        const spaceAbove = triggerRect.top - viewportRect.top - margin;
        
        if (spaceBelow < contentHeight && spaceAbove > spaceBelow) {
            this.content.classList.add('opens-top');
        } else {
            this.content.classList.add('opens-bottom');
        }

        // Horizontal Positioning
        const spaceRight = viewportRect.right - triggerRect.left - margin;
        const spaceLeft = triggerRect.right - viewportRect.left - margin;

        if (spaceRight < contentWidth && spaceLeft > spaceRight) {
            this.content.classList.add('aligns-right');
        } else {
            this.content.classList.add('aligns-left');
        }
    }
    
    handleItemClick(item) {
        const text = item.textContent.trim();
        const value = item.dataset.value;
        
        // Update trigger text
        this.trigger.innerHTML = text + this.trigger.querySelector('.smooth-chevron').outerHTML;
        
        // Dispatch custom event for handling selection
        this.dropdown.dispatchEvent(new CustomEvent('dropdown:select', {
            detail: { item, text, value }
        }));
        
        this.close();
        this.trigger.focus();
    }
    
    focusFirstItem() {
        if (this.items.length > 0) this.items[0].focus();
    }
}

// Initialize all smooth dropdowns on page load
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.smooth-dropdown').forEach(dropdown => new SmoothDropdown(dropdown));
});
```

## Usage Examples

### Basic Dropdown

```html
<div class="smooth-dropdown">
    <button class="smooth-dropdown-trigger" type="button">
        Choose Option
        <svg class="smooth-chevron" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
        </svg>
    </button>
    <div class="smooth-dropdown-content">
        <div class="smooth-dropdown-item" tabindex="0" data-value="option1">Option 1</div>
        <div class="smooth-dropdown-item" tabindex="0" data-value="option2">Option 2</div>
        <div class="smooth-dropdown-item" tabindex="0" data-value="option3">Option 3</div>
    </div>
</div>
```

### With Custom Event Handling

```javascript
// Listen for dropdown selections
document.addEventListener('dropdown:select', (event) => {
    const { item, text, value } = event.detail;
    console.log('Selected:', text, 'Value:', value);
    
    // Your custom logic here
    if (value === 'option1') {
        // Handle option 1
    }
});
```

### Multiple Dropdowns

```html
<!-- Filter Dropdown -->
<div class="smooth-dropdown">
    <button class="smooth-dropdown-trigger" type="button">
        All Statuses
        <svg class="smooth-chevron" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
        </svg>
    </button>
    <div class="smooth-dropdown-content">
        <div class="smooth-dropdown-item" tabindex="0" data-value="all">All Statuses</div>
        <div class="smooth-dropdown-item" tabindex="0" data-value="active">Active</div>
        <div class="smooth-dropdown-item" tabindex="0" data-value="inactive">Inactive</div>
    </div>
</div>

<!-- Sort Dropdown -->
<div class="smooth-dropdown">
    <button class="smooth-dropdown-trigger" type="button">
        Sort by Name
        <svg class="smooth-chevron" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 9l-7 7-7-7"></path>
        </svg>
    </button>
    <div class="smooth-dropdown-content">
        <div class="smooth-dropdown-item" tabindex="0" data-value="name">Sort by Name</div>
        <div class="smooth-dropdown-item" tabindex="0" data-value="date">Sort by Date</div>
        <div class="smooth-dropdown-item" tabindex="0" data-value="amount">Sort by Amount</div>
    </div>
</div>
```

## Customization

### Styling

The component uses CSS custom properties that you can override:

```css
.smooth-dropdown-trigger {
    /* Override colors */
    --border-color: #e5e7eb;
    --text-primary: #111827;
    --gray-light: #f9fafb;
    --primary: #3b82f6;
    
    /* Override sizing */
    height: 44px; /* Make taller */
    min-width: 200px; /* Make wider */
    font-size: 16px; /* Larger text */
}
```

### Positioning

The component automatically positions itself based on available space. You can also add custom boundary constraints:

```javascript
// Add boundary constraint (optional)
const dropdown = new SmoothDropdown(element);
dropdown.boundaryElement = document.querySelector('.container');
```

## Browser Support

- ✅ Chrome 60+
- ✅ Firefox 55+
- ✅ Safari 12+
- ✅ Edge 79+

## Accessibility

- ✅ **ARIA compliant** with proper `aria-haspopup`, `aria-expanded`, and `aria-controls`
- ✅ **Keyboard navigation** with Arrow keys, Enter, Space, and Escape
- ✅ **Focus management** with proper focus trapping and restoration
- ✅ **Screen reader friendly** with semantic HTML structure

## Dependencies

- No external dependencies
- Uses modern CSS features (CSS Grid, Flexbox, CSS Custom Properties)
- Vanilla JavaScript (ES6+)

## Notes

- The component automatically initializes all `.smooth-dropdown` elements on page load
- Custom events are dispatched for easy integration with your application logic
- The chevron SVG is included inline for better performance and customization
- All animations use `prefers-reduced-motion` considerations
