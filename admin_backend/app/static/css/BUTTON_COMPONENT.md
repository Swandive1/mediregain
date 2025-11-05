# Button Component System

A comprehensive button design system with consistent styling, sizes, and variants.

## Usage

### Basic Button
```html
<button class="btn btn-primary">Primary Button</button>
```

### Button with Icon
```html
<button class="btn btn-primary">
    <svg>...</svg>
    Button Text
</button>
```

### Link as Button
```html
<a href="/path" class="btn btn-primary">Link Button</a>
```

## Sizes

- `.btn-s` - Small (28px height, 12px icon)
- `.btn-m` - Medium (40px height, 16px icon) - Default
- `.btn-l` - Large (48px height, 20px icon)

## Variants

### Primary Actions
- `.btn-primary` - Blue background, white text
- `.btn-secondary` - Gray background, dark text
- `.btn-outline` - White background, gray border
- `.btn-ghost` - Transparent background

### Status Actions
- `.btn-success` - Green background, white text
- `.btn-danger` - Red background, white text

### Icon-Only Buttons
- `.btn-icon` - Icon-only button with hover effects

## Examples

### Small Primary Button
```html
<button class="btn btn-s btn-primary">
    <svg>...</svg>
    Small Button
</button>
```

### Large Outline Button
```html
<button class="btn btn-l btn-outline">
    <svg>...</svg>
    Large Button
</button>
```

### Icon-Only Button
```html
<button class="btn-icon" title="Close">
    <svg>...</svg>
</button>
```

### Button Group
```html
<div class="btn-group">
    <button class="btn btn-primary">Save</button>
    <button class="btn btn-outline">Cancel</button>
</div>
```

## Header Actions
For buttons in header actions area:
```html
<div class="header-actions">
    <button class="btn btn-outline">Import</button>
    <button class="btn btn-primary">Add Item</button>
</div>
```

## Accessibility

- All buttons include focus states
- Disabled state styling included
- Proper contrast ratios for all variants
- Screen reader friendly

## Migration from Old Styles

Old button classes have been moved to this design system:
- `.btn` → `.btn .btn-m` (medium is default)
- `.btn-primary` → `.btn .btn-primary`
- `.btn-outline` → `.btn .btn-outline`
- `.btn-icon` → `.btn-icon`

All existing functionality is preserved with enhanced consistency.
