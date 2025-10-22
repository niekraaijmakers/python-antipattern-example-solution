# CSS Theming Guide

This application demonstrates **modular CSS architecture** using CSS custom properties (variables) and separate component files.

## Available Themes

### Default Theme (`variables.css`)
- **Color Palette**: Purple/Blue gradient (modern, professional)
- **Spacing**: Standard spacing (comfortable, spacious)
- **Style**: Rounded corners, soft shadows
- **Best for**: Professional applications, clean design

### Alternative Theme (`variables-alt.css`)
- **Color Palette**: Warm earth tones (amber, brown, emerald)
- **Spacing**: Tighter/compact (more content visible)
- **Style**: Sharp corners, minimal shadows
- **Best for**: Warm, cozy feel, compact layouts

## How to Switch Themes

### Option 1: Edit `style.css` (Quick)
Open `web/css/style.css` and change line 8:

```css
/* Default theme */
@import url('variables.css');

/* Alternative theme */
@import url('variables-alt.css');
```

### Option 2: Create Your Own Theme
1. Copy `variables.css` to `variables-custom.css`
2. Modify the values to your liking
3. Import it in `style.css`

```css
@import url('variables-custom.css');
```

## Available CSS Variables

### Colors
- `--primary-color`: Main brand color
- `--secondary-color`: Accent/gradient color
- `--success-color`: Success states (green)
- `--danger-color`: Error/danger states (red)
- `--warning-color`: Warning states (orange)
- `--info-color`: Info states (blue)

### Text & Background
- `--text-color`: Primary text color
- `--text-light`: Secondary/muted text
- `--bg-color`: Page background
- `--card-bg`: Card/container background

### Layout
- `--border-color`: Border color for inputs/cards
- `--border-radius`: Corner roundness
- `--box-shadow`: Shadow for depth

### Spacing
- `--spacing-xs`: Extra small (0.5rem default)
- `--spacing-sm`: Small (1rem default)
- `--spacing-md`: Medium (1.5rem default)
- `--spacing-lg`: Large (2rem default)
- `--spacing-xl`: Extra large (3rem default)

## Creating Custom Themes

### Example: Dark Theme

```css
:root {
    /* Dark color palette */
    --primary-color: #3b82f6;
    --secondary-color: #8b5cf6;
    --success-color: #10b981;
    --danger-color: #ef4444;
    --warning-color: #f59e0b;
    --info-color: #06b6d4;
    
    /* Dark backgrounds */
    --text-color: #f3f4f6;
    --text-light: #9ca3af;
    --bg-color: #111827;
    --card-bg: #1f2937;
    
    /* Subtle borders */
    --border-color: #374151;
    --border-radius: 8px;
    --box-shadow: 0 4px 12px rgba(0, 0, 0, 0.5);
    
    /* Standard spacing */
    --spacing-xs: 0.5rem;
    --spacing-sm: 1rem;
    --spacing-md: 1.5rem;
    --spacing-lg: 2rem;
    --spacing-xl: 3rem;
}
```

## Benefits of This Architecture

✅ **Complete theme change** with one line change  
✅ **All components update** automatically  
✅ **No code duplication** - variables used everywhere  
✅ **Easy maintenance** - change once, applies everywhere  
✅ **Consistent design** - forced consistency through variables  
✅ **Rapid prototyping** - test different looks quickly  

## Component Files

The following component CSS files automatically use the variables:
- `btn.css` - Buttons use `--primary-color`, `--success-color`, etc.
- `alert.css` - Alerts use `--success-color`, `--danger-color`
- `badge.css` - Badges use color and spacing variables
- `hero.css` - Hero section uses spacing and color variables
- `style.css` - All other components use variables

## Testing Themes

1. Start the application: `./start.sh`
2. Edit `style.css` to use different variables file
3. Refresh browser (Ctrl+R / Cmd+R)
4. See instant theme change!

No need to restart the server or rebuild anything! 🎨

