# Design System Components

A comprehensive design system with consistent naming conventions using `ds-` prefix for all components.

## Naming Convention

All components use the `ds-` prefix followed by the component type and modifiers:
- `ds-btn` - Button component
- `ds-form-` - Form components  
- `ds-table-` - Table components
- `ds-filter-` - Filter components
- `ds-search-` - Search components
- `ds-dropdown-` - Dropdown components
- `ds-checkbox` - Checkbox components
- `ds-toggle` - Toggle switch components

## Component Categories

### 1. Button Components (`ds-btn`)

**Base Button:**
```html
<button class="ds-btn">Button</button>
```

**Button Sizes:**
- `ds-btn--sm` - Small (28px height)
- `ds-btn--md` - Medium (40px height) - Default
- `ds-btn--lg` - Large (48px height)

**Button Variants:**
- `ds-btn--primary` - Primary blue button
- `ds-btn--secondary` - Gray button
- `ds-btn--outline` - Outlined button
- `ds-btn--ghost` - Transparent button
- `ds-btn--danger` - Red button
- `ds-btn--success` - Green button
- `ds-btn--icon` - Icon-only button

**Examples:**
```html
<button class="ds-btn ds-btn--primary ds-btn--md">
    <svg>...</svg>
    Primary Button
</button>

<button class="ds-btn ds-btn--icon ds-btn--sm">
    <svg>...</svg>
</button>
```

### 2. Form Components (`ds-form-`)

**Form Container:**
```html
<div class="ds-form-container">
    <div class="ds-form-left">
        <div class="ds-form-section">
            <h3 class="ds-section-title">Section Title</h3>
            <div class="ds-form-group">
                <label for="input">Label</label>
                <input type="text" id="input" class="ds-input">
            </div>
        </div>
    </div>
    <div class="ds-form-right">
        <!-- Additional content -->
    </div>
</div>
```

**Form Layout:**
- `ds-form-container` - Main form container
- `ds-form-left` - Left column (flex: 2)
- `ds-form-right` - Right column (flex: 1)
- `ds-form-section` - Form section
- `ds-form-group` - Individual form field
- `ds-form-row` - Two-column grid layout

**Form Inputs:**
- `ds-input` - Standard input
- `ds-input--sm` - Small input (80px width)

### 3. Filter Components (`ds-filter-`)

```html
<div class="ds-filter-container">
    <div class="ds-filter-group">
        <label for="filter">Filter Label</label>
        <select id="filter" class="ds-select">
            <option value="">All Options</option>
        </select>
    </div>
</div>
```

### 4. Search Components (`ds-search-`)

```html
<div class="ds-search-box">
    <input type="text" placeholder="Search...">
    <button class="ds-search-clear">
        <svg>...</svg>
    </button>
</div>
```

### 5. Dropdown Components (`ds-dropdown-`)

```html
<div class="ds-dropdown-container">
    <button class="ds-dropdown-trigger">
        <svg>...</svg>
    </button>
    <div class="ds-dropdown-menu">
        <button class="ds-dropdown-item">
            <svg>...</svg>
            Item 1
        </button>
    </div>
</div>
```

### 6. Checkbox Components (`ds-checkbox`)

```html
<label class="ds-checkbox">
    <input type="checkbox">
    <span class="ds-checkbox-mark">
        <svg class="ds-checkbox-icon">...</svg>
    </span>
    Checkbox Label
</label>
```

### 7. Toggle Switch Components (`ds-toggle`)

```html
<label class="ds-toggle">
    <input type="checkbox">
    <span class="ds-toggle-slider"></span>
</label>

<!-- Danger variant -->
<label class="ds-toggle ds-toggle--danger">
    <input type="checkbox">
    <span class="ds-toggle-slider"></span>
</label>
```

### 8. Table Components (`ds-table-`)

**Table Structure:**
```html
<div class="ds-table-container">
    <table class="ds-table">
        <thead>
            <tr>
                <th class="ds-table-sortable">
                    Header
                    <svg class="ds-table-sort-icon">...</svg>
                </th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td class="ds-table-checkbox-column">
                    <label class="ds-table-checkbox">
                        <input type="checkbox">
                        <span class="ds-table-checkbox-mark">
                            <svg class="ds-table-checkbox-icon">...</svg>
                        </span>
                    </label>
                </td>
                <td class="ds-table-actions-column">
                    <div class="ds-table-actions">
                        <button class="ds-table-action-btn ds-table-action-btn--view">
                            <svg>...</svg>
                        </button>
                    </div>
                </td>
            </tr>
        </tbody>
    </table>
</div>
```

**Table Components:**
- `ds-table-container` - Table wrapper
- `ds-table` - Table element
- `ds-table-sortable` - Sortable column header
- `ds-table-sort-icon` - Sort icon
- `ds-table-checkbox-column` - Checkbox column
- `ds-table-checkbox` - Table checkbox
- `ds-table-actions-column` - Actions column
- `ds-table-actions` - Actions container
- `ds-table-action-btn` - Action button

**Action Button Variants:**
- `ds-table-action-btn--view` - View action
- `ds-table-action-btn--edit` - Edit action
- `ds-table-action-btn--delete` - Delete action
- `ds-table-action-btn--add` - Add action
- `ds-table-action-btn--link` - Link action
- `ds-table-action-btn--create` - Create action

### 9. Tab Components (`ds-tab-`)

```html
<div class="ds-tab-container">
    <div class="ds-tab-navigation">
        <button class="ds-tab-btn ds-tab-btn--active">
            Tab 1
            <span class="ds-tab-count">5</span>
        </button>
    </div>
    <div class="ds-tab-content">
        <div class="ds-tab-pane ds-tab-pane--active">
            Content
        </div>
    </div>
</div>
```

### 10. Pagination Components (`ds-pagination-`)

```html
<div class="ds-pagination-footer">
    <div class="ds-pagination">
        <div class="ds-pagination-controls">
            <button class="ds-pagination-btn">Previous</button>
            <button class="ds-pagination-btn ds-pagination-btn--active">1</button>
            <button class="ds-pagination-btn">Next</button>
        </div>
    </div>
    <div class="ds-pagination-info">
        Showing 1-10 of 100
    </div>
</div>
```

## Migration Guide

### Old Classes → New Classes

**Buttons:**
- `.btn` → `.ds-btn`
- `.btn-primary` → `.ds-btn--primary`
- `.btn-secondary` → `.ds-btn--secondary`
- `.btn-outline` → `.ds-btn--outline`
- `.btn-icon` → `.ds-btn--icon`

**Forms:**
- `.form-group` → `.ds-form-group`
- `.form-container` → `.ds-form-container`
- `.form-left` → `.ds-form-left`
- `.form-right` → `.ds-form-right`

**Tables:**
- `.modern-table` → `.ds-table`
- `.table-container` → `.ds-table-container`
- `.custom-checkbox` → `.ds-table-checkbox`
- `.action-btn` → `.ds-table-action-btn`

**Filters:**
- `.filter-dropdowns` → `.ds-filter-container`
- `.filter-group` → `.ds-filter-group`
- `.filter-select` → `.ds-select`

**Search:**
- `.search-box` → `.ds-search-box`
- `.search-clear` → `.ds-search-clear`

**Dropdowns:**
- `.dropdown-menu-container` → `.ds-dropdown-container`
- `.dropdown-trigger` → `.ds-dropdown-trigger`
- `.dropdown-menu` → `.ds-dropdown-menu`
- `.dropdown-item` → `.ds-dropdown-item`

## Benefits

1. **Consistency**: All components follow the same naming pattern
2. **Maintainability**: Centralized component styles
3. **Scalability**: Easy to add new components
4. **Accessibility**: Built-in focus states and proper contrast
5. **Performance**: Optimized CSS with minimal specificity conflicts
6. **Documentation**: Clear component structure and usage

## Usage

Include the design system CSS after your main stylesheet:

```html
<link rel="stylesheet" href="style.css">
<link rel="stylesheet" href="designsystem.css">
```

All components are self-contained and can be used independently or in combination.
