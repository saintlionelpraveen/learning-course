"""CSS Course — Comprehensive seed data (GeeksforGeeks-style)."""
from ..models.course import Course
from .helpers import add_module, add_lesson, add_quiz


def seed_css(db):
    c = Course(title="CSS — Styling & Layout", slug="css", icon="🎨", color="#264de4",
               description="Master CSS from selectors to animations. Build beautiful, responsive layouts with Flexbox, Grid, and modern techniques.",
               difficulty="Beginner to Advanced", estimated_hours=30)
    db.add(c); db.flush()

    # ─── Module 1: CSS Basics ───────────────────
    m = add_module(db, c.id, "CSS Fundamentals", "fundamentals",
                   "Selectors, properties, colors, and typography", 0, "🖌️")

    l = add_lesson(db, m.id, 0, "Introduction to CSS", "intro-css",
        """<h2>What is CSS?</h2>
<p><strong>CSS (Cascading Style Sheets)</strong> controls visual presentation — colors, fonts, spacing, layout, and animations.</p>
<h3>3 Ways to Add CSS</h3>
<ol><li><strong>Inline</strong>: <code>style</code> attribute (worst — avoid)</li>
<li><strong>Internal</strong>: <code>&lt;style&gt;</code> tag in <code>&lt;head&gt;</code> (OK for single pages)</li>
<li><strong>External</strong>: Separate <code>.css</code> file linked with <code>&lt;link&gt;</code> (best practice)</li></ol>
<div class='syntax-box'><code>selector { property: value; }</code></div>
<h3>The Cascade</h3>
<p>When multiple rules target the same element, CSS uses <strong>specificity</strong> to decide which wins:</p>
<p>Inline styles > ID selectors > Class selectors > Tag selectors</p>
<div class='concept-box'><h3>💡 Real-World Analogy</h3>
<p>CSS is like a fashion stylist — HTML provides the body structure, CSS chooses the clothes, colors, and overall look.</p></div>""",
        '/* External CSS */\n* {\n  margin: 0;\n  padding: 0;\n  box-sizing: border-box;\n}\n\nbody {\n  font-family: "Segoe UI", Arial, sans-serif;\n  background-color: #f5f5f5;\n  color: #333;\n  line-height: 1.6;\n}\n\nh1 {\n  color: #264de4;\n  text-align: center;\n  font-size: 2.5rem;\n  margin-bottom: 1rem;\n}\n\np {\n  font-size: 1rem;\n  max-width: 600px;\n  margin: 0 auto;\n}',
        "Style a page with a blue heading, dark gray body text, and a light gray background.",
        "Use rem units instead of px for responsive sizing.", "",
        "fade-in", "beginner", 10)
    add_quiz(db, l.id, "CSS Basics Quiz", [
        ("What does CSS stand for?", "Cascading Style Sheets", "Computer Style Sheets",
         "Creative Style System", "Colorful Style Sheets", "a"),
        ("Which method is best for adding CSS?", "Inline styles", "Internal style tag", "External stylesheet", "JavaScript", "c"),
        ("Which has highest specificity?", "Class selector", "Tag selector", "ID selector", "Universal selector", "c"),
    ])

    l = add_lesson(db, m.id, 1, "CSS Selectors", "selectors",
        """<h2>CSS Selectors Reference</h2>
<table class='info-table'><tr><th>Selector</th><th>Example</th><th>Selects</th></tr>
<tr><td>Element</td><td><code>p</code></td><td>All &lt;p&gt; elements</td></tr>
<tr><td>Class</td><td><code>.card</code></td><td>Elements with class="card"</td></tr>
<tr><td>ID</td><td><code>#header</code></td><td>Element with id="header"</td></tr>
<tr><td>Descendant</td><td><code>div p</code></td><td>&lt;p&gt; inside &lt;div&gt;</td></tr>
<tr><td>Child</td><td><code>ul > li</code></td><td>Direct &lt;li&gt; children of &lt;ul&gt;</td></tr>
<tr><td>Adjacent</td><td><code>h2 + p</code></td><td>&lt;p&gt; immediately after &lt;h2&gt;</td></tr>
<tr><td>Attribute</td><td><code>input[type="email"]</code></td><td>Email inputs</td></tr>
<tr><td>Pseudo-class</td><td><code>a:hover</code></td><td>Links on hover</td></tr>
<tr><td>Pseudo-element</td><td><code>p::first-line</code></td><td>First line of paragraphs</td></tr>
<tr><td>Group</td><td><code>h1, h2, h3</code></td><td>All listed elements</td></tr>
<tr><td>Universal</td><td><code>*</code></td><td>All elements</td></tr></table>
<h3>Pseudo-classes</h3>
<p><code>:hover</code>, <code>:focus</code>, <code>:first-child</code>, <code>:last-child</code>, <code>:nth-child(n)</code>, <code>:not()</code></p>""",
        '/* Element selector */\np { color: #333; }\n\n/* Class selector */\n.card { border-radius: 12px; }\n\n/* Combined selectors */\n.card.featured { border: 2px solid gold; }\n\n/* Child selector */\nnav > ul > li { display: inline-block; }\n\n/* Attribute selector */\ninput[type="email"] { border-color: blue; }\n\n/* Pseudo-classes */\ntr:nth-child(even) { background: #f0f0f0; }\nli:first-child { font-weight: bold; }\na:hover { color: #6C63FF; }\n\n/* Pseudo-elements */\np::first-letter { font-size: 2em; color: #264de4; }\n.card::before { content: "★ "; color: gold; }',
        "Style a navigation menu where the current page link has a different color and links change on hover.",
        "Use :hover for hover effects and a class like .active for the current page.", "",
        "slide-up", "beginner", 15)

    l = add_lesson(db, m.id, 2, "Colors, Backgrounds & Gradients", "colors-backgrounds",
        """<h2>CSS Colors & Backgrounds</h2>
<h3>Color Formats</h3>
<table class='info-table'><tr><th>Format</th><th>Example</th><th>Notes</th></tr>
<tr><td>Named</td><td><code>red</code>, <code>tomato</code></td><td>140+ named colors</td></tr>
<tr><td>Hex</td><td><code>#FF6B6B</code></td><td>Most common format</td></tr>
<tr><td>RGB</td><td><code>rgb(255, 107, 107)</code></td><td>Red, Green, Blue (0-255)</td></tr>
<tr><td>RGBA</td><td><code>rgba(255, 107, 107, 0.5)</code></td><td>With alpha transparency</td></tr>
<tr><td>HSL</td><td><code>hsl(0, 100%, 71%)</code></td><td>Hue, Saturation, Lightness</td></tr>
<tr><td>HSLA</td><td><code>hsla(0, 100%, 71%, 0.5)</code></td><td>HSL with transparency</td></tr></table>
<h3>Gradients</h3>
<ul><li><code>linear-gradient()</code> — smooth color transition in one direction</li>
<li><code>radial-gradient()</code> — circular gradient from center</li>
<li><code>conic-gradient()</code> — like a pie chart</li></ul>
<div class='concept-box'><h3>💡 Pro Tip</h3>
<p>Use HSL for colors — it's more intuitive. Adjust lightness for variants: <code>hsl(230, 60%, 50%)</code> → <code>hsl(230, 60%, 30%)</code> for darker variant.</p></div>""",
        '/* Solid colors */\n.primary { color: #6C63FF; }\n.danger { color: hsl(0, 80%, 60%); }\n.translucent { background: rgba(0, 0, 0, 0.5); }\n\n/* Gradients */\n.gradient-bg {\n  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);\n}\n\n.sunset {\n  background: linear-gradient(to right, #f093fb, #f5576c, #fda085);\n}\n\n.radial-glow {\n  background: radial-gradient(circle at center, #6C63FF 0%, transparent 70%);\n}\n\n/* Background image */\n.hero {\n  background: linear-gradient(rgba(0,0,0,0.6), rgba(0,0,0,0.6)),\n              url("hero.jpg") center/cover no-repeat;\n  color: white;\n  padding: 100px;\n}',
        "Create a hero section with a gradient overlay on a background image.",
        "Layer a semi-transparent gradient over the background image for text readability.", "",
        "fade-in", "beginner", 15)

    l = add_lesson(db, m.id, 3, "Typography & Google Fonts", "typography",
        """<h2>CSS Typography</h2>
<h3>Font Properties</h3>
<table class='info-table'><tr><th>Property</th><th>Values</th><th>Example</th></tr>
<tr><td><code>font-family</code></td><td>Font stack</td><td><code>"Inter", sans-serif</code></td></tr>
<tr><td><code>font-size</code></td><td>px, rem, em, %</td><td><code>1.125rem</code></td></tr>
<tr><td><code>font-weight</code></td><td>100-900</td><td><code>600</code></td></tr>
<tr><td><code>line-height</code></td><td>Unitless ratio</td><td><code>1.6</code></td></tr>
<tr><td><code>letter-spacing</code></td><td>em, px</td><td><code>0.05em</code></td></tr>
<tr><td><code>text-transform</code></td><td>uppercase, lowercase</td><td><code>uppercase</code></td></tr>
<tr><td><code>text-decoration</code></td><td>none, underline</td><td><code>none</code></td></tr>
<tr><td><code>text-shadow</code></td><td>x y blur color</td><td><code>2px 2px 4px #000</code></td></tr></table>
<h3>Google Fonts</h3>
<p>Free, high-quality fonts. Add via <code>&lt;link&gt;</code> tag or <code>@import</code>.</p>
<div class='concept-box'><h3>Typography Scale</h3>
<p>Use a consistent scale ratio (like 1.25) for heading sizes: 1rem → 1.25rem → 1.563rem → 1.953rem → 2.441rem</p></div>""",
        '/* Import Google Font */\n@import url("https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap");\n\n:root {\n  --font-body: "Inter", system-ui, sans-serif;\n  --font-code: "Fira Code", monospace;\n}\n\nbody {\n  font-family: var(--font-body);\n  font-size: 16px;\n  line-height: 1.6;\n  color: #1a1a2e;\n}\n\nh1 { font-size: 2.5rem; font-weight: 700; letter-spacing: -0.02em; }\nh2 { font-size: 2rem; font-weight: 600; }\nh3 { font-size: 1.5rem; font-weight: 600; }\n\n.subtitle {\n  font-size: 1.25rem;\n  color: #666;\n  font-weight: 400;\n}\n\ncode {\n  font-family: var(--font-code);\n  background: #f0f0f5;\n  padding: 2px 6px;\n  border-radius: 4px;\n  font-size: 0.9em;\n}',
        "Set up a complete typography system using Inter font with a modular scale.",
        "Use CSS custom properties for font families and a consistent size scale.", "",
        "scale-in", "intermediate", 15)

    # ─── Module 2: Box Model & Layout ───────────────────
    m = add_module(db, c.id, "Box Model & Positioning", "box-model",
                   "The CSS box model, display, and positioning", 1, "📦")

    l = add_lesson(db, m.id, 0, "The Box Model", "box-model",
        """<h2>The CSS Box Model</h2>
<p>Every HTML element is a rectangular box with 4 layers:</p>
<div style='text-align:center;padding:15px;'>
<strong>Content</strong> → <strong>Padding</strong> → <strong>Border</strong> → <strong>Margin</strong></div>
<h3>box-sizing</h3>
<ul><li><code>content-box</code> (default): width = content only</li>
<li><code>border-box</code>: width = content + padding + border (recommended!)</li></ul>
<h3>Margin Collapse</h3>
<p>Vertical margins between adjacent elements collapse — the larger margin wins. This doesn't happen with horizontal margins or flexbox/grid items.</p>
<div class='concept-box'><h3>💡 Always Use border-box</h3>
<p><code>*, *::before, *::after { box-sizing: border-box; }</code><br>This makes sizing predictable — a 300px div stays 300px regardless of padding.</p></div>""",
        '/* Universal box-sizing reset */\n*, *::before, *::after {\n  box-sizing: border-box;\n}\n\n.card {\n  width: 320px;\n  padding: 24px;\n  margin: 16px;\n  border: 2px solid #e0e0e0;\n  border-radius: 12px;\n  background: white;\n  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);\n}\n\n/* Margin collapse example */\n.section-1 { margin-bottom: 30px; }\n.section-2 { margin-top: 20px; }\n/* Gap between them is 30px (NOT 50px) — margin collapse! */\n\n/* Padding shortcuts */\n.example {\n  padding: 10px;              /* all sides */\n  padding: 10px 20px;         /* vertical | horizontal */\n  padding: 10px 20px 15px;    /* top | horizontal | bottom */\n  padding: 10px 20px 15px 5px; /* top | right | bottom | left */\n}',
        "Create a card component with proper padding, margin, border-radius, and box-shadow.",
        "Always set box-sizing: border-box on all elements.", "",
        "fade-in", "beginner", 10)
    add_quiz(db, l.id, "Box Model Quiz", [
        ("What does box-sizing: border-box include in width?", "Content only", "Content + padding", "Content + padding + border", "Everything including margin", "c"),
        ("What happens with vertical margins between siblings?", "They add up", "They collapse", "They multiply", "Nothing", "b"),
        ("What is padding?", "Space outside border", "Space between content and border", "The border itself", "Content area", "b"),
    ])

    l = add_lesson(db, m.id, 1, "Display Property", "display",
        """<h2>CSS Display Property</h2>
<table class='info-table'><tr><th>Value</th><th>Behavior</th><th>Example Elements</th></tr>
<tr><td><code>block</code></td><td>Full width, new line</td><td>div, p, h1-h6, section</td></tr>
<tr><td><code>inline</code></td><td>Width = content, same line</td><td>span, a, strong, em</td></tr>
<tr><td><code>inline-block</code></td><td>Inline + width/height</td><td>img, button, input</td></tr>
<tr><td><code>none</code></td><td>Hidden (removed from flow)</td><td>—</td></tr>
<tr><td><code>flex</code></td><td>Flexbox container</td><td>layouts</td></tr>
<tr><td><code>grid</code></td><td>Grid container</td><td>complex layouts</td></tr></table>
<h3>visibility vs display: none</h3>
<ul><li><code>display: none</code> — removes from page flow (no space)</li>
<li><code>visibility: hidden</code> — invisible but occupies space</li>
<li><code>opacity: 0</code> — transparent but clickable</li></ul>""",
        '.block { display: block; width: 100%; }\n.inline { display: inline; /* width/height ignored */ }\n.inline-block { display: inline-block; width: 100px; height: 100px; }\n\n/* Horizontal nav with inline-block */\n.nav-links li {\n  display: inline-block;\n  padding: 10px 20px;\n}\n\n/* Hidden element */\n.hidden { display: none; }\n.invisible { visibility: hidden; } /* still takes space */\n.transparent { opacity: 0; } /* still clickable */\n\n/* Show on hover */\n.dropdown:hover .dropdown-menu {\n  display: block;\n}',
        "Create a horizontal navigation using display: inline-block.",
        "Use inline-block for horizontal layout of block-like elements.", "",
        "slide-up", "beginner", 10)

    l = add_lesson(db, m.id, 2, "Position & Z-index", "position",
        """<h2>CSS Position Property</h2>
<table class='info-table'><tr><th>Value</th><th>Relative To</th><th>Scrolls?</th><th>In Flow?</th></tr>
<tr><td><code>static</code></td><td>Normal flow</td><td>Yes</td><td>Yes</td></tr>
<tr><td><code>relative</code></td><td>Its normal position</td><td>Yes</td><td>Yes</td></tr>
<tr><td><code>absolute</code></td><td>Nearest positioned ancestor</td><td>Yes</td><td>No</td></tr>
<tr><td><code>fixed</code></td><td>Viewport</td><td>No</td><td>No</td></tr>
<tr><td><code>sticky</code></td><td>Scroll position</td><td>Partially</td><td>Yes</td></tr></table>
<h3>Z-index</h3>
<p>Controls stacking order of positioned elements. Higher z-index = on top.</p>
<div class='concept-box'><h3>💡 Real-World Examples</h3>
<p><strong>Fixed</strong>: Sticky headers, chat widgets, cookie banners<br>
<strong>Absolute</strong>: Tooltips, dropdown menus, badges<br>
<strong>Sticky</strong>: Table headers, sidebar navigation</p></div>""",
        '/* Fixed header */\n.header {\n  position: fixed;\n  top: 0;\n  left: 0;\n  right: 0;\n  z-index: 1000;\n  background: rgba(255,255,255,0.95);\n  backdrop-filter: blur(10px);\n}\n\n/* Relative + Absolute (parent-child) */\n.card {\n  position: relative;\n}\n\n.badge {\n  position: absolute;\n  top: -8px;\n  right: -8px;\n  background: #ff4444;\n  color: white;\n  border-radius: 50%;\n  width: 24px;\n  height: 24px;\n  display: flex;\n  align-items: center;\n  justify-content: center;\n  font-size: 12px;\n}\n\n/* Sticky sidebar */\n.sidebar {\n  position: sticky;\n  top: 80px;\n  height: fit-content;\n}',
        "Create a card with an absolute-positioned notification badge in the top-right corner.",
        "The parent must have position: relative for the absolute child to position relative to it.", "",
        "scale-in", "intermediate", 15)

    # ─── Module 3: Flexbox ───────────────────
    m = add_module(db, c.id, "Flexbox Layout", "flexbox",
                   "Master one-dimensional layouts with Flexbox", 2, "📐")

    l = add_lesson(db, m.id, 0, "Flexbox Container Properties", "flex-container",
        """<h2>CSS Flexbox</h2>
<p>Flexbox is a <strong>one-dimensional</strong> layout method for arranging items in rows or columns.</p>
<h3>Container Properties</h3>
<table class='info-table'><tr><th>Property</th><th>Values</th><th>Default</th></tr>
<tr><td><code>display</code></td><td>flex, inline-flex</td><td>—</td></tr>
<tr><td><code>flex-direction</code></td><td>row, column, row-reverse, column-reverse</td><td>row</td></tr>
<tr><td><code>justify-content</code></td><td>flex-start, center, flex-end, space-between, space-around, space-evenly</td><td>flex-start</td></tr>
<tr><td><code>align-items</code></td><td>stretch, flex-start, center, flex-end, baseline</td><td>stretch</td></tr>
<tr><td><code>flex-wrap</code></td><td>nowrap, wrap, wrap-reverse</td><td>nowrap</td></tr>
<tr><td><code>gap</code></td><td>length</td><td>0</td></tr></table>
<div class='concept-box'><h3>💡 Real-World Uses</h3>
<p>Navigation bars, card grids, centering content, footer layouts, form layouts — Flexbox handles all of these elegantly.</p></div>""",
        '/* Navigation bar */\n.navbar {\n  display: flex;\n  justify-content: space-between;\n  align-items: center;\n  padding: 1rem 2rem;\n  background: #1a1a2e;\n}\n\n.nav-links {\n  display: flex;\n  gap: 2rem;\n  list-style: none;\n}\n\n/* Center anything */\n.centered {\n  display: flex;\n  justify-content: center;\n  align-items: center;\n  min-height: 100vh;\n}\n\n/* Card row */\n.card-grid {\n  display: flex;\n  flex-wrap: wrap;\n  gap: 1.5rem;\n}\n\n.card {\n  flex: 1 1 300px; /* grow, shrink, basis */\n  max-width: 400px;\n}',
        "Create a navigation bar with logo on left and links on right using Flexbox.",
        "Use justify-content: space-between for logo-left, links-right pattern.", "",
        "fade-in", "intermediate", 15)
    add_quiz(db, l.id, "Flexbox Quiz", [
        ("Which property defines a flex container?", "flex: 1", "display: flex", "position: flex", "layout: flex", "b"),
        ("Which aligns items on the main axis?", "align-items", "align-content", "justify-content", "justify-items", "c"),
        ("What does flex-wrap: wrap do?", "Prevents wrapping", "Allows items to wrap to next line", "Reverses direction", "Hides overflow", "b"),
    ])

    l = add_lesson(db, m.id, 1, "Flexbox Item Properties", "flex-items",
        """<h2>Flex Item Properties</h2>
<table class='info-table'><tr><th>Property</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>flex-grow</code></td><td>How much item grows</td><td><code>1</code> (grow equally)</td></tr>
<tr><td><code>flex-shrink</code></td><td>How much item shrinks</td><td><code>0</code> (don't shrink)</td></tr>
<tr><td><code>flex-basis</code></td><td>Initial size before growing</td><td><code>200px</code></td></tr>
<tr><td><code>flex</code></td><td>Shorthand: grow shrink basis</td><td><code>1 0 300px</code></td></tr>
<tr><td><code>align-self</code></td><td>Override align-items for one item</td><td><code>flex-end</code></td></tr>
<tr><td><code>order</code></td><td>Visual order (default 0)</td><td><code>-1</code> (move first)</td></tr></table>
<h3>Common Patterns</h3>
<ul><li><code>flex: 1</code> — grow to fill available space</li>
<li><code>flex: 0 0 auto</code> — don't grow or shrink (fixed size)</li>
<li><code>flex: 1 1 300px</code> — grow/shrink from 300px base</li></ul>""",
        '/* Holy Grail Layout with Flexbox */\n.page {\n  display: flex;\n  flex-direction: column;\n  min-height: 100vh;\n}\n\n.header, .footer {\n  flex: 0 0 auto; /* Fixed height */\n  padding: 1rem;\n}\n\n.content {\n  display: flex;\n  flex: 1; /* Takes remaining space */\n}\n\n.sidebar {\n  flex: 0 0 250px; /* Fixed width sidebar */\n  padding: 1rem;\n}\n\n.main {\n  flex: 1; /* Fills remaining width */\n  padding: 2rem;\n}\n\n/* Responsive: stack on mobile */\n@media (max-width: 768px) {\n  .content { flex-direction: column; }\n  .sidebar { flex-basis: auto; }\n}',
        "Build the Holy Grail layout (header, footer, sidebar, main content) using only Flexbox.",
        "Use flex-direction: column for the outer container and row for the content area.", "",
        "slide-up", "intermediate", 20)

    # ─── Module 4: CSS Grid ───────────────────
    m = add_module(db, c.id, "CSS Grid Layout", "grid",
                   "Master two-dimensional layouts with CSS Grid", 3, "📊")

    l = add_lesson(db, m.id, 0, "Grid Container & Tracks", "grid-container",
        """<h2>CSS Grid</h2>
<p>Grid is a <strong>two-dimensional</strong> layout system — rows AND columns simultaneously.</p>
<h3>Grid Container Properties</h3>
<table class='info-table'><tr><th>Property</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>display: grid</code></td><td>Create grid container</td><td>—</td></tr>
<tr><td><code>grid-template-columns</code></td><td>Define columns</td><td><code>1fr 2fr 1fr</code></td></tr>
<tr><td><code>grid-template-rows</code></td><td>Define rows</td><td><code>auto 1fr auto</code></td></tr>
<tr><td><code>gap</code></td><td>Spacing between cells</td><td><code>20px</code></td></tr>
<tr><td><code>grid-template-areas</code></td><td>Named areas</td><td><code>"header header"</code></td></tr></table>
<h3>The fr Unit</h3>
<p><code>fr</code> = fractional unit. <code>1fr 2fr 1fr</code> = the middle column gets 2x the space.</p>
<h3>repeat() and minmax()</h3>
<p><code>repeat(3, 1fr)</code> = three equal columns<br>
<code>repeat(auto-fill, minmax(250px, 1fr))</code> = responsive grid that auto-fills!</p>""",
        '/* Simple 3-column grid */\n.grid {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n  gap: 20px;\n}\n\n/* Responsive auto-fill grid */\n.auto-grid {\n  display: grid;\n  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));\n  gap: 1.5rem;\n}\n\n/* Named grid areas */\n.page-layout {\n  display: grid;\n  grid-template-areas:\n    "header  header  header"\n    "sidebar main    main"\n    "footer  footer  footer";\n  grid-template-columns: 250px 1fr 1fr;\n  grid-template-rows: auto 1fr auto;\n  min-height: 100vh;\n  gap: 1rem;\n}\n\n.header  { grid-area: header; }\n.sidebar { grid-area: sidebar; }\n.main    { grid-area: main; }\n.footer  { grid-area: footer; }',
        "Create a responsive product grid that shows 4 columns on desktop, 2 on tablet, 1 on mobile.",
        "Use repeat(auto-fill, minmax(250px, 1fr)) for automatic responsive behavior.", "",
        "fade-in", "intermediate", 20)
    add_quiz(db, l.id, "CSS Grid Quiz", [
        ("CSS Grid is for ____ layouts.", "One-dimensional", "Two-dimensional", "Three-dimensional", "Responsive only", "b"),
        ("What does 1fr mean?", "1 pixel", "1 fraction of available space", "1 foot", "1 percent", "b"),
        ("Which property defines grid columns?", "grid-columns", "columns", "grid-template-columns", "column-count", "c"),
    ])

    l = add_lesson(db, m.id, 1, "Grid Item Placement", "grid-items",
        """<h2>Grid Item Placement</h2>
<h3>Spanning Cells</h3>
<table class='info-table'><tr><th>Property</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>grid-column</code></td><td>Column start / end</td><td><code>1 / 3</code> (span 2 cols)</td></tr>
<tr><td><code>grid-row</code></td><td>Row start / end</td><td><code>1 / 4</code> (span 3 rows)</td></tr>
<tr><td><code>grid-column: span N</code></td><td>Span N columns</td><td><code>span 2</code></td></tr>
<tr><td><code>grid-column: 1 / -1</code></td><td>Full width</td><td>Spans all columns</td></tr></table>
<h3>Flexbox vs Grid</h3>
<ul><li><strong>Flexbox</strong>: 1D layouts (navbars, card rows, centering)</li>
<li><strong>Grid</strong>: 2D layouts (page layouts, dashboards, image galleries)</li>
<li>They work great <strong>together</strong>: Grid for page layout, Flexbox for components</li></ul>""",
        '/* Dashboard layout */\n.dashboard {\n  display: grid;\n  grid-template-columns: repeat(4, 1fr);\n  gap: 1.5rem;\n  padding: 2rem;\n}\n\n.stats-wide { grid-column: span 2; }\n.stats-full { grid-column: 1 / -1; }\n\n.chart-large {\n  grid-column: span 3;\n  grid-row: span 2;\n}\n\n/* Image gallery with varying sizes */\n.gallery {\n  display: grid;\n  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));\n  grid-auto-rows: 200px;\n  gap: 10px;\n}\n\n.gallery .featured {\n  grid-column: span 2;\n  grid-row: span 2;\n}\n\n.gallery img {\n  width: 100%;\n  height: 100%;\n  object-fit: cover;\n  border-radius: 8px;\n}',
        "Build a dashboard layout with stat cards of varying sizes using grid spanning.",
        "Use grid-column: span 2 for wide cards and grid-column: 1 / -1 for full width.", "",
        "scale-in", "intermediate", 20)

    # ─── Module 5: Responsive Design ───────────────────
    m = add_module(db, c.id, "Responsive Design", "responsive",
                   "Build websites that work on all screen sizes", 4, "📱")

    l = add_lesson(db, m.id, 0, "Media Queries & Breakpoints", "media-queries",
        """<h2>Responsive Design with Media Queries</h2>
<h3>Mobile-First Approach</h3>
<p>Write CSS for mobile first, then add complexity for larger screens with <code>min-width</code> queries.</p>
<h3>Common Breakpoints</h3>
<table class='info-table'><tr><th>Device</th><th>Breakpoint</th><th>Query</th></tr>
<tr><td>Mobile</td><td>Default</td><td>Base styles</td></tr>
<tr><td>Tablet</td><td>768px</td><td><code>@media (min-width: 768px)</code></td></tr>
<tr><td>Desktop</td><td>1024px</td><td><code>@media (min-width: 1024px)</code></td></tr>
<tr><td>Large Desktop</td><td>1280px</td><td><code>@media (min-width: 1280px)</code></td></tr></table>
<h3>Viewport Meta Tag</h3>
<p>Essential for responsive design: <code>&lt;meta name="viewport" content="width=device-width, initial-scale=1.0"&gt;</code></p>""",
        '/* Mobile-first base styles */\n.container {\n  width: 100%;\n  padding: 1rem;\n}\n\n.grid {\n  display: grid;\n  grid-template-columns: 1fr;\n  gap: 1rem;\n}\n\n/* Tablet */\n@media (min-width: 768px) {\n  .container { max-width: 720px; margin: 0 auto; }\n  .grid { grid-template-columns: repeat(2, 1fr); }\n  .mobile-only { display: none; }\n}\n\n/* Desktop */\n@media (min-width: 1024px) {\n  .container { max-width: 960px; }\n  .grid { grid-template-columns: repeat(3, 1fr); }\n}\n\n/* Large Desktop */\n@media (min-width: 1280px) {\n  .container { max-width: 1200px; }\n  .grid { grid-template-columns: repeat(4, 1fr); }\n}\n\n/* Dark mode preference */\n@media (prefers-color-scheme: dark) {\n  body { background: #1a1a2e; color: #e0e0e0; }\n}',
        "Make a card grid responsive: 1 column on mobile, 2 on tablet, 3 on desktop.",
        "Start with mobile styles and use @media (min-width) for larger screens.", "",
        "slide-up", "intermediate", 15)

    l = add_lesson(db, m.id, 1, "Responsive Units & Images", "responsive-units",
        """<h2>Responsive CSS Units</h2>
<table class='info-table'><tr><th>Unit</th><th>Relative To</th><th>Use Case</th></tr>
<tr><td><code>rem</code></td><td>Root font-size</td><td>Font sizes, spacing</td></tr>
<tr><td><code>em</code></td><td>Parent font-size</td><td>Component-level sizing</td></tr>
<tr><td><code>%</code></td><td>Parent element</td><td>Widths, heights</td></tr>
<tr><td><code>vw</code></td><td>Viewport width</td><td>Full-width sections</td></tr>
<tr><td><code>vh</code></td><td>Viewport height</td><td>Full-height hero</td></tr>
<tr><td><code>clamp()</code></td><td>Min, preferred, max</td><td>Fluid typography</td></tr></table>
<h3>Fluid Typography</h3>
<p><code>clamp(min, preferred, max)</code> creates text that scales smoothly between breakpoints.</p>
<h3>Responsive Images</h3>
<p>Use <code>max-width: 100%</code> and <code>object-fit</code> for images that scale properly.</p>""",
        '/* Fluid typography */\nh1 {\n  font-size: clamp(1.5rem, 4vw, 3rem);\n}\n\np {\n  font-size: clamp(0.9rem, 2vw, 1.125rem);\n}\n\n/* Responsive container */\n.container {\n  width: min(90%, 1200px);\n  margin-inline: auto;\n}\n\n/* Responsive images */\nimg {\n  max-width: 100%;\n  height: auto;\n  display: block;\n}\n\n.hero-img {\n  width: 100%;\n  height: 50vh;\n  object-fit: cover;\n}\n\n/* Aspect ratio */\n.video-wrapper {\n  aspect-ratio: 16 / 9;\n  width: 100%;\n}\n\n.video-wrapper iframe {\n  width: 100%;\n  height: 100%;\n}',
        "Create a hero section with fluid typography that scales from mobile to desktop.",
        "Use clamp() for font sizes: clamp(min, preferred, max).", "",
        "fade-in", "intermediate", 15)

    # ─── Module 6: Transitions & Animations ───────────────────
    m = add_module(db, c.id, "Animations & Transitions", "animations",
                   "Bring your pages to life with CSS motion", 5, "✨")

    l = add_lesson(db, m.id, 0, "CSS Transitions", "transitions",
        """<h2>CSS Transitions</h2>
<p>Transitions animate property changes smoothly over a duration.</p>
<h3>Syntax</h3>
<div class='syntax-box'><code>transition: property duration timing-function delay;</code></div>
<h3>Timing Functions</h3>
<ul><li><code>ease</code> — slow start, fast middle, slow end (default)</li>
<li><code>linear</code> — constant speed</li>
<li><code>ease-in</code> — slow start</li>
<li><code>ease-out</code> — slow end</li>
<li><code>ease-in-out</code> — slow start and end</li>
<li><code>cubic-bezier()</code> — custom curve</li></ul>
<div class='concept-box'><h3>⚡ Performance Tip</h3>
<p>Only animate <code>transform</code> and <code>opacity</code> — they don't trigger layout or paint. Avoid animating width, height, top, left, margin, padding.</p></div>""",
        '/* Button hover effect */\n.btn {\n  padding: 12px 28px;\n  background: #6C63FF;\n  color: white;\n  border: none;\n  border-radius: 8px;\n  cursor: pointer;\n  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);\n  transform: translateY(0);\n}\n\n.btn:hover {\n  background: #5a52e0;\n  transform: translateY(-3px);\n  box-shadow: 0 10px 30px rgba(108, 99, 255, 0.4);\n}\n\n.btn:active {\n  transform: translateY(-1px);\n}\n\n/* Card lift effect */\n.card {\n  transition: transform 0.3s ease, box-shadow 0.3s ease;\n}\n\n.card:hover {\n  transform: translateY(-8px);\n  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);\n}\n\n/* Image zoom on hover */\n.img-container {\n  overflow: hidden;\n  border-radius: 8px;\n}\n\n.img-container img {\n  transition: transform 0.5s ease;\n}\n\n.img-container:hover img {\n  transform: scale(1.1);\n}',
        "Create a card that lifts up with a shadow on hover, and an image that zooms on hover.",
        "Use transform: translateY for lift effect. Wrap image in overflow: hidden container for zoom.", "",
        "pulse", "intermediate", 15)

    l = add_lesson(db, m.id, 1, "CSS Keyframe Animations", "keyframes",
        """<h2>CSS @keyframes Animations</h2>
<p>Keyframes define multi-step animations that can run automatically.</p>
<h3>Syntax</h3>
<pre><code>@keyframes name {
  0%   { /* start state */ }
  50%  { /* middle state */ }
  100% { /* end state */ }</code></pre>
<h3>Animation Properties</h3>
<table class='info-table'><tr><th>Property</th><th>Values</th></tr>
<tr><td><code>animation-name</code></td><td>keyframe name</td></tr>
<tr><td><code>animation-duration</code></td><td>time (e.g., 0.6s)</td></tr>
<tr><td><code>animation-timing-function</code></td><td>ease, linear, etc.</td></tr>
<tr><td><code>animation-delay</code></td><td>wait before starting</td></tr>
<tr><td><code>animation-iteration-count</code></td><td>number or infinite</td></tr>
<tr><td><code>animation-direction</code></td><td>normal, reverse, alternate</td></tr>
<tr><td><code>animation-fill-mode</code></td><td>forwards, backwards, both</td></tr></table>""",
        '@keyframes slideInUp {\n  from {\n    opacity: 0;\n    transform: translateY(30px);\n  }\n  to {\n    opacity: 1;\n    transform: translateY(0);\n  }\n}\n\n@keyframes pulse {\n  0%, 100% { transform: scale(1); }\n  50% { transform: scale(1.05); }\n}\n\n@keyframes spin {\n  to { transform: rotate(360deg); }\n}\n\n@keyframes gradient {\n  0% { background-position: 0% 50%; }\n  50% { background-position: 100% 50%; }\n  100% { background-position: 0% 50%; }\n}\n\n/* Usage */\n.card { animation: slideInUp 0.6s ease forwards; }\n.badge { animation: pulse 2s ease-in-out infinite; }\n.loader { animation: spin 1s linear infinite; }\n\n.animated-bg {\n  background: linear-gradient(270deg, #6C63FF, #f093fb, #f5576c);\n  background-size: 600% 600%;\n  animation: gradient 8s ease infinite;\n}\n\n/* Staggered animations */\n.card:nth-child(1) { animation-delay: 0.1s; }\n.card:nth-child(2) { animation-delay: 0.2s; }\n.card:nth-child(3) { animation-delay: 0.3s; }',
        "Create a loading spinner and a staggered card entrance animation.",
        "Use animation-delay on nth-child for staggered effects.", "",
        "fade-in", "advanced", 20)
    add_quiz(db, l.id, "Animations Quiz", [
        ("Which CSS property creates smooth hover effects?", "animation", "transform", "transition", "keyframes", "c"),
        ("Which properties are cheapest to animate?", "width and height", "margin and padding", "transform and opacity", "color and background", "c"),
        ("How do you make an animation repeat forever?", "animation-loop: true", "animation-iteration-count: infinite", "animation-repeat: always", "infinite: true", "b"),
    ])

    # ─── Module 7: CSS Variables & Advanced ───────────────────
    m = add_module(db, c.id, "Advanced CSS Techniques", "advanced",
                   "CSS Variables, transforms, and modern features", 6, "🔧")

    l = add_lesson(db, m.id, 0, "CSS Custom Properties (Variables)", "css-variables",
        """<h2>CSS Custom Properties (Variables)</h2>
<p>CSS Variables let you store values and reuse them throughout your stylesheet.</p>
<h3>Syntax</h3>
<ul><li>Define: <code>--variable-name: value;</code></li>
<li>Use: <code>var(--variable-name, fallback);</code></li></ul>
<h3>Advantages</h3>
<ul><li>✅ Single source of truth for colors, sizes, fonts</li>
<li>✅ Easy theme switching (dark/light mode)</li>
<li>✅ Can be changed with JavaScript at runtime</li>
<li>✅ Follow CSS cascade and inheritance</li></ul>
<div class='concept-box'><h3>💡 Real-World Use</h3>
<p>Every major design system (Material Design, Bootstrap, Tailwind) uses CSS variables for theming. Change one variable, and the entire site updates.</p></div>""",
        ':root {\n  /* Colors */\n  --primary: #6C63FF;\n  --primary-dark: #5a52e0;\n  --bg: #ffffff;\n  --bg-secondary: #f5f5f5;\n  --text: #1a1a2e;\n  --text-light: #666;\n  --border: #e0e0e0;\n  --shadow: rgba(0, 0, 0, 0.1);\n\n  /* Spacing */\n  --space-sm: 0.5rem;\n  --space-md: 1rem;\n  --space-lg: 2rem;\n  --space-xl: 4rem;\n\n  /* Border radius */\n  --radius-sm: 6px;\n  --radius-md: 12px;\n  --radius-lg: 24px;\n}\n\n/* Dark theme */\n[data-theme="dark"] {\n  --bg: #0f0f23;\n  --bg-secondary: #1a1a2e;\n  --text: #e0e0e0;\n  --text-light: #a0a0a0;\n  --border: #2a2a3e;\n  --shadow: rgba(0, 0, 0, 0.4);\n}\n\n/* Usage */\nbody {\n  background: var(--bg);\n  color: var(--text);\n}\n\n.card {\n  background: var(--bg-secondary);\n  border-radius: var(--radius-md);\n  padding: var(--space-lg);\n  box-shadow: 0 4px 20px var(--shadow);\n}\n\n.btn {\n  background: var(--primary);\n  border-radius: var(--radius-sm);\n  padding: var(--space-sm) var(--space-md);\n}',
        "Create a complete design system with CSS variables for colors, spacing, and typography.",
        "Define variables in :root and create a dark theme by overriding them.", "",
        "fade-in", "advanced", 20)

    l = add_lesson(db, m.id, 1, "CSS Transforms & Filters", "transforms",
        """<h2>CSS Transforms & Filters</h2>
<h3>2D Transforms</h3>
<table class='info-table'><tr><th>Function</th><th>Effect</th><th>Example</th></tr>
<tr><td><code>translateX/Y()</code></td><td>Move element</td><td><code>translateY(-10px)</code></td></tr>
<tr><td><code>scale()</code></td><td>Resize</td><td><code>scale(1.2)</code></td></tr>
<tr><td><code>rotate()</code></td><td>Rotate</td><td><code>rotate(45deg)</code></td></tr>
<tr><td><code>skew()</code></td><td>Skew</td><td><code>skewX(10deg)</code></td></tr></table>
<h3>CSS Filters</h3>
<table class='info-table'><tr><th>Filter</th><th>Effect</th></tr>
<tr><td><code>blur(5px)</code></td><td>Gaussian blur</td></tr>
<tr><td><code>brightness(1.2)</code></td><td>Adjust brightness</td></tr>
<tr><td><code>contrast(1.5)</code></td><td>Adjust contrast</td></tr>
<tr><td><code>grayscale(1)</code></td><td>Convert to grayscale</td></tr>
<tr><td><code>saturate(2)</code></td><td>Increase saturation</td></tr>
<tr><td><code>drop-shadow()</code></td><td>Shadow (works on transparent images)</td></tr></table>
<h3>Glassmorphism</h3>
<p>Modern frosted glass effect using <code>backdrop-filter: blur()</code>.</p>""",
        '/* Glassmorphism card */\n.glass-card {\n  background: rgba(255, 255, 255, 0.1);\n  backdrop-filter: blur(15px);\n  -webkit-backdrop-filter: blur(15px);\n  border: 1px solid rgba(255, 255, 255, 0.2);\n  border-radius: 16px;\n  padding: 2rem;\n}\n\n/* Image hover with filter */\n.gallery img {\n  transition: filter 0.3s ease, transform 0.3s ease;\n}\n\n.gallery img:hover {\n  filter: brightness(1.1) saturate(1.3);\n  transform: scale(1.05);\n}\n\n/* Grayscale to color on hover */\n.team-photo {\n  filter: grayscale(1);\n  transition: filter 0.5s ease;\n}\n\n.team-photo:hover {\n  filter: grayscale(0);\n}\n\n/* 3D card tilt effect */\n.card-3d {\n  perspective: 1000px;\n}\n\n.card-3d:hover {\n  transform: rotateY(5deg) rotateX(5deg);\n}',
        "Create a glassmorphism card with backdrop-filter and a grayscale-to-color image hover.",
        "Use backdrop-filter: blur() for glass effect. Include -webkit- prefix for Safari.", "",
        "scale-in", "advanced", 20)

    return c
