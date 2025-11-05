# Form Component System

A comprehensive form design system with consistent styling for all form elements.

## Usage

### Basic Form Structure
```html
<div class="form-container">
    <div class="form-left">
        <div class="form-section">
            <h3 class="section-title">Basic Information</h3>
            <div class="form-group">
                <label for="name">Name</label>
                <input type="text" id="name" class="form-input">
            </div>
        </div>
    </div>
    <div class="form-right">
        <!-- Additional form content -->
    </div>
</div>
```

### Form Groups
```html
<div class="form-group">
    <label for="email">Email</label>
    <input type="email" id="email" class="form-input">
</div>

<div class="form-row">
    <div class="form-group">
        <label for="first-name">First Name</label>
        <input type="text" id="first-name" class="form-input">
    </div>
    <div class="form-group">
        <label for="last-name">Last Name</label>
        <input type="text" id="last-name" class="form-input">
    </div>
</div>
```

### Filter Dropdowns
```html
<div class="filter-dropdowns">
    <div class="filter-group">
        <label for="status-filter">Status</label>
        <select id="status-filter" class="filter-select">
            <option value="">All Status</option>
            <option value="active">Active</option>
            <option value="inactive">Inactive</option>
        </select>
    </div>
</div>
```

### Search Components
```html
<div class="search-box">
    <input type="text" placeholder="Search...">
    <button class="search-clear">
        <svg>...</svg>
    </button>
</div>
```

### Dropdown Components
```html
<div class="dropdown-input">
    <input type="text" placeholder="Select option..." readonly>
    <div class="dropdown-arrow">
        <svg>...</svg>
    </div>
</div>
```

### Checkbox Components
```html
<label class="custom-checkbox">
    <input type="checkbox">
    <span class="checkmark">
        <svg class="check-icon">...</svg>
    </span>
    Checkbox Label
</label>
```

### Toggle Switches
```html
<label class="toggle-switch">
    <input type="checkbox">
    <span class="toggle-slider"></span>
</label>

<!-- Red variant for destructive actions -->
<label class="toggle-switch toggle-switch-red">
    <input type="checkbox">
    <span class="toggle-slider"></span>
</label>
```

## Form Elements

### Input Types
- `.form-input` - Standard input styling
- `.form-input-small` - Small input (80px width)
- `.filter-select` - Filter dropdown styling
- `.search-box input` - Search input styling

### Form Layout
- `.form-container` - Main form container
- `.form-left` - Left column (flex: 2)
- `.form-right` - Right column (flex: 1)
- `.form-section` - Form section with title
- `.form-row` - Two-column grid layout
- `.form-group` - Individual form field

### Specialized Components
- `.filter-dropdowns` - Filter container
- `.filter-group` - Individual filter
- `.search-box` - Search input container
- `.dropdown-input` - Custom dropdown
- `.custom-checkbox` - Custom checkbox
- `.toggle-switch` - Toggle switch

## Styling Features

### Focus States
- Blue border on focus
- Blue shadow ring for accessibility
- Smooth transitions

### Hover States
- Subtle background changes
- Color transitions
- Interactive feedback

### Responsive Design
- Grid layouts adapt to screen size
- Form rows stack on mobile
- Consistent spacing

## Accessibility

- Proper label associations
- Focus indicators
- Keyboard navigation support
- Screen reader friendly
- High contrast ratios

## Migration from Old Styles

Old form classes have been moved to this design system:
- `.form-group` → `.form-group` (enhanced)
- `.filter-dropdowns` → `.filter-dropdowns` (enhanced)
- `.search-box` → `.search-box` (enhanced)
- `.dropdown-input` → `.dropdown-input` (enhanced)
- `.custom-checkbox` → `.custom-checkbox` (enhanced)
- `.toggle-switch` → `.toggle-switch` (enhanced)

All existing functionality is preserved with enhanced consistency and accessibility.
