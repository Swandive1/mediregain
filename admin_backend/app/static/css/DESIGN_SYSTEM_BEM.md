# Design System - BEM Style with ds- Namespace

A comprehensive design system following BEM methodology with consistent naming conventions and reusable components.

## Naming Convention

**Core Grammar:**
```
.ds-[component][__element][--modifier][--token][--token2]
.is-[state]
.has-[state]
```

**Namespace:** `ds-`  
**Separators:** `__` for elements, `--` for modifiers  
**States:** `is-` (self) and `has-` (descendant/aggregate)  
**Tokens:** kebab-case

## Global Tokens

### Size Tokens
- `--size-xs` (0.75rem)
- `--size-sm` (0.875rem) 
- `--size-md` (1rem)
- `--size-lg` (1.125rem)
- `--size-xl` (1.25rem)

### Color Tokens
- `--color-primary` (#3b82f6)
- `--color-neutral` (#6b7280)
- `--color-success` (#16a34a)
- `--color-warning` (#f59e0b)
- `--color-danger` (#dc2626)
- `--color-info` (#0ea5e9)

### Elevation Tokens
- `--elev-0` (none)
- `--elev-1` (subtle)
- `--elev-2` (medium)
- `--elev-3` (high)
- `--elev-4` (higher)
- `--elev-5` (highest)

## Components

### 1. Button Component (`ds-btn`)

**Base Button:**
```html
<button class="ds-btn">Button</button>
```

**Button Variants:**
- `ds-btn--variant-solid` - Solid background
- `ds-btn--variant-soft` - Soft background
- `ds-btn--variant-outline` - Outlined border
- `ds-btn--variant-ghost` - Transparent
- `ds-btn--variant-link` - Link style
- `ds-btn--variant-tonal` - Tonal background

**Button Colors:**
- `ds-btn--color-primary` - Primary blue
- `ds-btn--color-neutral` - Neutral gray
- `ds-btn--color-success` - Success green
- `ds-btn--color-warning` - Warning yellow
- `ds-btn--color-danger` - Danger red
- `ds-btn--color-info` - Info blue

**Button Sizes:**
- `ds-btn--size-xs` - Extra small
- `ds-btn--size-sm` - Small
- `ds-btn--size-md` - Medium (default)
- `ds-btn--size-lg` - Large
- `ds-btn--size-xl` - Extra large

**Button Shapes:**
- `ds-btn--shape-square` - Square corners
- `ds-btn--shape-rounded` - Rounded (default)
- `ds-btn--shape-pill` - Pill shaped

**Icon Buttons:**
- `ds-btn--icon` - Icon-only button
- `ds-btn__icon--start` - Icon at start
- `ds-btn__icon--end` - Icon at end

**Examples:**
```html
<!-- Primary solid button -->
<button class="ds-btn ds-btn--variant-solid ds-btn--color-primary ds-btn--size-md">
  <span class="ds-btn__icon--start">
    <svg>...</svg>
  </span>
  Save
</button>

<!-- Icon-only button -->
<button class="ds-btn ds-btn--icon ds-btn--variant-ghost ds-btn--color-neutral">
  <svg>...</svg>
</button>

<!-- Loading state -->
<button class="ds-btn ds-btn--variant-solid ds-btn--color-primary is-loading">
  <span class="ds-btn__icon--start">
    <svg>...</svg>
  </span>
  Saving...
</button>
```

### 2. Link Component (`ds-link`)

```html
<a href="#" class="ds-link ds-link--size-md">Link</a>
<a href="#" class="ds-link ds-link--muted">Muted Link</a>
```

### 3. Field Component (`ds-field`)

**Field Structure:**
```html
<div class="ds-field ds-field--size-md ds-field--density-cozy">
  <label class="ds-field__label">Email Address</label>
  <div class="ds-field__control">
    <input type="email" class="ds-input ds-input--type-email" />
    <span class="ds-field__affix--end">
      <svg>...</svg>
    </span>
  </div>
  <p class="ds-field__hint">We'll never share your email</p>
  <p class="ds-field__error">Please enter a valid email</p>
</div>
```

**Field Sizes:**
- `ds-field--size-xs` - Extra small
- `ds-field--size-sm` - Small
- `ds-field--size-md` - Medium
- `ds-field--size-lg` - Large
- `ds-field--size-xl` - Extra large

**Field Density:**
- `ds-field--density-compact` - Compact spacing
- `ds-field--density-cozy` - Cozy spacing (default)
- `ds-field--density-comfortable` - Comfortable spacing

**Field Elements:**
- `ds-field__label` - Field label
- `ds-field__control` - Input wrapper
- `ds-field__affix--start` - Prefix (icon/text before)
- `ds-field__affix--end` - Suffix (icon/text after)
- `ds-field__hint` - Help text
- `ds-field__error` - Error message
- `ds-field__success` - Success message
- `ds-field__counter` - Character counter

### 4. Input Component (`ds-input`)

**Text Input:**
```html
<input type="text" class="ds-input ds-input--type-text" placeholder="Enter text" />
```

**Input Types:**
- `ds-input--type-text` - Text input
- `ds-input--type-password` - Password input
- `ds-input--type-search` - Search input
- `ds-input--type-number` - Number input
- `ds-input--type-email` - Email input
- `ds-input--type-tel` - Telephone input
- `ds-input--type-url` - URL input

**Input Modifiers:**
- `ds-input--with-icon-start` - Icon at start
- `ds-input--with-icon-end` - Icon at end
- `ds-input--monospace` - Monospace font

**Textarea:**
```html
<textarea class="ds-textarea" placeholder="Enter message"></textarea>
```

### 5. Select Component (`ds-select`)

```html
<select class="ds-select">
  <option value="">Choose option</option>
  <option value="1">Option 1</option>
</select>

<select class="ds-select ds-select--with-icon-start">
  <option value="">Choose option</option>
</select>
```

### 6. Checkbox Component (`ds-checkbox`)

```html
<label class="ds-checkbox">
  <input type="checkbox" />
  <span class="ds-checkbox__box"></span>
  <span class="ds-checkbox__label">Checkbox Label</span>
</label>
```

### 7. Radio Component (`ds-radio`)

```html
<label class="ds-radio">
  <input type="radio" name="option" />
  <span class="ds-radio__dot"></span>
  <span class="ds-radio__label">Radio Option</span>
</label>
```

### 8. Switch Component (`ds-switch`)

```html
<label class="ds-switch">
  <input type="checkbox" />
  <span class="ds-switch__track">
    <span class="ds-switch__thumb"></span>
  </span>
  <span class="ds-switch__label">Switch Label</span>
</label>
```

### 9. Dropdown Component (`ds-dropdown`)

```html
<div class="ds-dropdown">
  <button class="ds-dropdown__trigger">
    Options
    <svg>...</svg>
  </button>
  <div class="ds-dropdown__menu">
    <button class="ds-dropdown__item">Edit</button>
    <button class="ds-dropdown__item ds-dropdown__item--state-danger">Delete</button>
    <div class="ds-dropdown__separator"></div>
    <div class="ds-dropdown__section">
      <button class="ds-dropdown__item">Settings</button>
    </div>
  </div>
</div>
```

**Dropdown States:**
- `ds-dropdown__item--state-selected` - Selected item
- `ds-dropdown__item--state-disabled` - Disabled item
- `ds-dropdown__item--state-danger` - Danger item

**Dropdown Placement:**
- `ds-dropdown--placement-top-start`
- `ds-dropdown--placement-top-end`
- `ds-dropdown--placement-bottom-start`
- `ds-dropdown--placement-bottom-end`
- `ds-dropdown--placement-left-start`
- `ds-dropdown--placement-left-end`
- `ds-dropdown--placement-right-start`
- `ds-dropdown--placement-right-end`

### 10. Table Component (`ds-table`)

**Table Structure:**
```html
<div class="ds-table ds-table--variant-bordered ds-table--density-cozy">
  <div class="ds-table__toolbar">
    <div class="ds-table__filter">
      <input class="ds-input" placeholder="Filter..." />
    </div>
    <div class="ds-table__actions">
      <button class="ds-btn ds-btn--variant-solid ds-btn--color-primary">Add</button>
    </div>
  </div>
  
  <div class="ds-table__container">
    <table class="ds-table__table">
      <thead class="ds-table__head">
        <tr class="ds-table__row">
          <th class="ds-table__cell ds-table__cell--kind-checkbox">
            <label class="ds-checkbox">
              <input type="checkbox" />
              <span class="ds-checkbox__box"></span>
            </label>
          </th>
          <th class="ds-table__cell ds-table__cell--kind-text">
            Name
            <span class="ds-table__sort ds-table__sort--state-asc">
              <svg>...</svg>
            </span>
          </th>
          <th class="ds-table__cell ds-table__cell--kind-numeric">Total</th>
          <th class="ds-table__cell ds-table__cell--kind-action">Actions</th>
        </tr>
      </thead>
      <tbody class="ds-table__body">
        <tr class="ds-table__row ds-table__row--state-selected">
          <td class="ds-table__cell ds-table__cell--kind-checkbox">
            <label class="ds-checkbox">
              <input type="checkbox" checked />
              <span class="ds-checkbox__box"></span>
            </label>
          </td>
          <td class="ds-table__cell ds-table__cell--kind-text">John Doe</td>
          <td class="ds-table__cell ds-table__cell--kind-numeric">$1,234.56</td>
          <td class="ds-table__cell ds-table__cell--kind-action">
            <button class="ds-btn ds-btn--icon ds-btn--variant-ghost">
              <svg>...</svg>
            </button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
  
  <div class="ds-table__pagination">
    <div class="ds-pagination">
      <ul class="ds-pagination__list">
        <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-prev">Previous</a></li>
        <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-page ds-pagination__item--state-current">1</a></li>
        <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-page">2</a></li>
        <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-ellipsis">...</a></li>
        <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-next">Next</a></li>
      </ul>
    </div>
  </div>
</div>
```

**Table Variants:**
- `ds-table--variant-bordered` - Bordered table
- `ds-table--variant-borderless` - Borderless table
- `ds-table--variant-zebra` - Zebra striping
- `ds-table--variant-sticky-header` - Sticky header

**Table Density:**
- `ds-table--density-compact` - Compact spacing
- `ds-table--density-cozy` - Cozy spacing (default)
- `ds-table--density-comfortable` - Comfortable spacing

**Table Cell Kinds:**
- `ds-table__cell--kind-text` - Text content
- `ds-table__cell--kind-numeric` - Numeric content
- `ds-table__cell--kind-checkbox` - Checkbox column
- `ds-table__cell--kind-action` - Action buttons
- `ds-table__cell--kind-badge` - Badge content

**Table Cell Alignment:**
- `ds-table__cell--align-start` - Left aligned
- `ds-table__cell--align-center` - Center aligned
- `ds-table__cell--align-end` - Right aligned

**Table Cell Sticky:**
- `ds-table__cell--sticky-left` - Sticky left
- `ds-table__cell--sticky-right` - Sticky right

**Table Row States:**
- `ds-table__row--state-selected` - Selected row
- `ds-table__row--state-expanded` - Expanded row
- `ds-table__row--state-editable` - Editable row

**Table Sort States:**
- `ds-table__sort--state-none` - No sort
- `ds-table__sort--state-asc` - Ascending sort
- `ds-table__sort--state-desc` - Descending sort

### 11. Pagination Component (`ds-pagination`)

```html
<div class="ds-pagination">
  <ul class="ds-pagination__list">
    <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-first">First</a></li>
    <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-prev">Previous</a></li>
    <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-page">1</a></li>
    <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-page ds-pagination__item--state-current">2</a></li>
    <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-page">3</a></li>
    <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-ellipsis">...</a></li>
    <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-next">Next</a></li>
    <li><a href="#" class="ds-pagination__item ds-pagination__item--kind-last">Last</a></li>
  </ul>
</div>
```

**Pagination Item Kinds:**
- `ds-pagination__item--kind-page` - Page number
- `ds-pagination__item--kind-prev` - Previous button
- `ds-pagination__item--kind-next` - Next button
- `ds-pagination__item--kind-first` - First button
- `ds-pagination__item--kind-last` - Last button
- `ds-pagination__item--kind-ellipsis` - Ellipsis

**Pagination Item States:**
- `ds-pagination__item--state-current` - Current page
- `ds-pagination__item--state-disabled` - Disabled item

## States

### Self States (`is-`)
- `is-hovered` - Hover state
- `is-focused` - Focus state
- `is-focus-visible` - Focus visible state
- `is-active` - Active state
- `is-pressed` - Pressed state
- `is-open` - Open state
- `is-expanded` - Expanded state
- `is-collapsed` - Collapsed state
- `is-selected` - Selected state
- `is-highlighted` - Highlighted state
- `is-loading` - Loading state
- `is-busy` - Busy state
- `is-disabled` - Disabled state
- `is-readonly` - Readonly state
- `is-required` - Required state
- `is-valid` - Valid state
- `is-invalid` - Invalid state
- `is-checked` - Checked state
- `is-indeterminate` - Indeterminate state
- `is-dragover` - Drag over state

### Aggregate States (`has-`)
- `has-error` - Has error state
- `has-warning` - Has warning state
- `has-success` - Has success state

## Usage Examples

### Form with Validation
```html
<div class="ds-field has-error">
  <label class="ds-field__label">Email Address</label>
  <div class="ds-field__control">
    <input type="email" class="ds-input ds-input--type-email is-invalid" />
    <span class="ds-field__affix--end">
      <svg>...</svg>
    </span>
  </div>
  <p class="ds-field__error">Please enter a valid email address</p>
</div>
```

### Button with Loading State
```html
<button class="ds-btn ds-btn--variant-solid ds-btn--color-primary is-loading">
  <span class="ds-btn__icon--start">
    <svg>...</svg>
  </span>
  Saving...
</button>
```

### Dropdown with States
```html
<div class="ds-dropdown is-open">
  <button class="ds-dropdown__trigger">Options</button>
  <div class="ds-dropdown__menu">
    <button class="ds-dropdown__item ds-dropdown__item--state-selected">Edit</button>
    <button class="ds-dropdown__item ds-dropdown__item--state-disabled">Copy</button>
    <button class="ds-dropdown__item ds-dropdown__item--state-danger">Delete</button>
  </div>
</div>
```

## Benefits

1. **Consistency**: All components follow the same naming pattern
2. **Predictability**: Easy to understand component structure
3. **Maintainability**: Centralized component styles
4. **Scalability**: Easy to add new components and modifiers
5. **Accessibility**: Built-in focus states and proper contrast
6. **Performance**: Optimized CSS with minimal specificity conflicts
7. **Documentation**: Clear component structure and usage patterns

## Migration from Old System

### Old → New Mapping

**Buttons:**
- `.btn` → `.ds-btn`
- `.btn-primary` → `.ds-btn--variant-solid ds-btn--color-primary`
- `.btn-secondary` → `.ds-btn--variant-soft ds-btn--color-neutral`
- `.btn-outline` → `.ds-btn--variant-outline ds-btn--color-primary`
- `.btn-icon` → `.ds-btn--icon`

**Forms:**
- `.form-group` → `.ds-field`
- `.form-input` → `.ds-input`
- `.form-select` → `.ds-select`

**Tables:**
- `.modern-table` → `.ds-table`
- `.table-container` → `.ds-table__container`
- `.custom-checkbox` → `.ds-checkbox`

**Filters:**
- `.filter-dropdowns` → `.ds-table__filter`
- `.filter-group` → `.ds-field`
- `.filter-select` → `.ds-select`

This design system provides a solid foundation for building consistent, accessible, and maintainable user interfaces.
