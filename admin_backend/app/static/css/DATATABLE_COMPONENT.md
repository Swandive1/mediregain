# Data Table Component

This document describes the reusable data table component created from the extracted table styles.

## Overview

The data table component provides a consistent, reusable set of styles for displaying tabular data across the application. All classes are prefixed with `datatable-` to avoid conflicts and ensure reusability.

## Files

- **designsystem.css** - Contains all data table component styles
- **base.html** - Includes the designsystem.css file
- **manage-lots.html** - Example implementation using the new classes

## Basic Usage

### Simple Table Structure

```html
<div class="datatable-container">
    <table class="datatable">
        <thead>
            <tr>
                <th class="datatable-checkbox-column">
                    <label class="datatable-custom-checkbox">
                        <input type="checkbox" id="select-all">
                        <span class="datatable-checkmark">
                            <svg class="datatable-check-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path stroke="none" d="M0 0h24v24H0z" fill="none"/>
                                <path d="M5 12l5 5l10 -10" />
                            </svg>
                        </span>
                    </label>
                </th>
                <th class="datatable-sortable">Column Header</th>
                <th class="datatable-actions-column">Actions</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td class="datatable-checkbox-column">
                    <label class="datatable-custom-checkbox">
                        <input type="checkbox" class="row-checkbox">
                        <span class="datatable-checkmark">
                            <svg class="datatable-check-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                                <path stroke="none" d="M0 0h24v24H0z" fill="none"/>
                                <path d="M5 12l5 5l10 -10" />
                            </svg>
                        </span>
                    </label>
                </td>
                <td>Data Cell</td>
                <td class="datatable-actions-cell">
                    <div class="datatable-action-buttons">
                        <button class="datatable-action-btn datatable-edit-btn">
                            <i class="edit-icon"></i>
                        </button>
                        <button class="datatable-action-btn datatable-delete-btn">
                            <i class="delete-icon"></i>
                        </button>
                    </div>
                </td>
            </tr>
        </tbody>
    </table>
</div>
```

### Tabbed Table Structure

```html
<div class="datatable-tab-navigation">
    <button class="datatable-tab-btn active" data-tab="tab1">
        Tab 1 <span class="datatable-tab-count live">5</span>
    </button>
    <button class="datatable-tab-btn" data-tab="tab2">
        Tab 2 <span class="datatable-tab-count pending">3</span>
    </button>
</div>

<div class="datatable-tab-content">
    <div id="tab1" class="datatable-tab-pane active">
        <div class="datatable-tab-header">
            <h3>Tab 1 Title</h3>
            <p>Tab 1 description</p>
            <div class="datatable-tab-actions">
                <button class="btn btn-primary">Action Button</button>
            </div>
        </div>
        
        <div class="datatable-container">
            <table class="datatable">
                <!-- Table content -->
            </table>
        </div>
    </div>
</div>
```

## Available Classes

### Container Classes
- `.datatable-container` - Wrapper for table with horizontal scroll
- `.datatable` - Main table class

### Header Classes
- `.datatable-checkbox-column` - Column for checkboxes
- `.datatable-sortable` - Sortable column header
- `.datatable-actions-column` - Actions column header

### Cell Classes
- `.datatable-checkbox-column` - Checkbox cell
- `.datatable-actions-cell` - Actions cell
- `.datatable-product-info-cell` - Product information cell
- `.datatable-category-cell` - Category cell
- `.datatable-date-cell` - Date cell
- `.datatable-status-cell` - Status cell

### Status Badge Classes
- `.datatable-status-badge` - Base status badge
- `.datatable-status-badge.status-live` - Live status
- `.datatable-status-badge.status-pending` - Pending status
- `.datatable-status-badge.status-missing` - Missing status
- `.datatable-status-badge.status-inactive` - Inactive status

### Action Button Classes
- `.datatable-action-btn` - Base action button
- `.datatable-edit-btn` - Edit button
- `.datatable-delete-btn` - Delete button
- `.datatable-add-btn` - Add button

### Tab Navigation Classes
- `.datatable-tab-navigation` - Tab navigation container
- `.datatable-tab-btn` - Tab button
- `.datatable-tab-content` - Tab content container
- `.datatable-tab-pane` - Individual tab pane
- `.datatable-tab-header` - Tab header
- `.datatable-tab-actions` - Tab action buttons

### Checkbox Classes
- `.datatable-custom-checkbox` - Custom checkbox container
- `.datatable-checkmark` - Checkbox visual element
- `.datatable-check-icon` - Check icon

### Pagination Classes
- `.datatable-pagination-footer` - Pagination footer
- `.datatable-pagination` - Pagination container
- `.datatable-pagination-controls` - Pagination controls

## JavaScript Integration

When using the data table component, make sure to update any JavaScript selectors to use the new class names:

```javascript
// Old selectors
document.querySelectorAll('.tab-btn')
document.querySelectorAll('.tab-pane')
document.querySelectorAll('.modern-table')

// New selectors
document.querySelectorAll('.datatable-tab-btn')
document.querySelectorAll('.datatable-tab-pane')
document.querySelectorAll('.datatable')
```

## Responsive Design

The component includes responsive design features:
- Horizontal scrolling on mobile devices
- Responsive tab navigation
- Optimized spacing for smaller screens

## Customization

All styles use CSS custom properties (variables) for easy theming:
- `--primary-color`
- `--text-primary`
- `--text-secondary`
- `--border-color`
- `--background-color`

## Migration from Old Classes

To migrate existing tables to use the new component:

1. Replace `modern-table` with `datatable`
2. Replace `table-container` with `datatable-container`
3. Replace `checkbox-column` with `datatable-checkbox-column`
4. Replace `sortable` with `datatable-sortable`
5. Replace `actions-column` with `datatable-actions-column`
6. Update tab-related classes with `datatable-` prefix
7. Update JavaScript selectors to use new class names

## Example Implementation

See `manage-lots.html` for a complete example of the data table component in use with tabbed navigation, checkboxes, sortable columns, and action buttons.
