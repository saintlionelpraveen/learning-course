"""HTML Course — Comprehensive seed data (GeeksforGeeks-style)."""
from ..models.course import Course
from .helpers import add_module, add_lesson, add_quiz


def seed_html(db):
    c = Course(title="HTML — Web Structure", slug="html", icon="🌐", color="#E44D26",
               description="Master HTML from basics to semantic web. Build structured, accessible web pages with real-world examples.",
               difficulty="Beginner to Advanced", estimated_hours=25)
    db.add(c); db.flush()

    # ─── Module 1: HTML Basics ───────────────────
    m = add_module(db, c.id, "HTML Fundamentals", "fundamentals",
                   "Learn the building blocks of every web page", 0, "📝")

    l = add_lesson(db, m.id, 0, "What is HTML?", "what-is-html",
        """<h2>What is HTML?</h2>
<p><strong>HTML (HyperText Markup Language)</strong> is the standard language for creating web pages. It describes the <em>structure</em> of a web page using elements.</p>
<div class='concept-box'><h3>🔑 Key Concepts</h3>
<ul><li>HTML elements tell the browser how to display content</li>
<li>Elements are represented by <strong>tags</strong> like <code>&lt;h1&gt;</code>, <code>&lt;p&gt;</code>, <code>&lt;img&gt;</code></li>
<li>Browsers render the page based on these tags — they don't display the tags themselves</li></ul></div>
<h3>How the Web Works</h3>
<p>When you visit a website, your browser requests an HTML file from a server. The browser reads the HTML and renders the page visually.</p>
<div class='concept-box'><h3>💡 Real-World Analogy</h3>
<p>Think of HTML as the <strong>skeleton</strong> of a building — it provides the structure. CSS is the paint and decor, and JavaScript is the electricity that makes things interactive.</p></div>""",
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <title>My First Page</title>\n</head>\n<body>\n  <h1>Hello, World!</h1>\n  <p>This is my very first web page.</p>\n  <p>HTML is <strong>easy</strong> to learn!</p>\n</body>\n</html>',
        "Create an HTML page with a heading 'Welcome to My Website' and two paragraphs describing yourself.",
        "Use <h1> for the heading and <p> for paragraphs. Don't forget <!DOCTYPE html>.",
        '<!DOCTYPE html>\n<html>\n<head><title>About Me</title></head>\n<body>\n  <h1>Welcome to My Website</h1>\n  <p>Hi! I am a web developer learning HTML.</p>\n  <p>I love building websites and learning new technologies.</p>\n</body>\n</html>',
        "fade-in", "beginner", 10)
    add_quiz(db, l.id, "HTML Basics Quiz", [
        ("What does HTML stand for?", "Hyper Text Markup Language", "High Tech Modern Language",
         "Hyper Transfer Markup Language", "Home Tool Markup Language", "a",
         "HTML = HyperText Markup Language, the standard for creating web pages."),
        ("Which tag is used for the largest heading?", "<h6>", "<heading>", "<h1>", "<head>", "c",
         "<h1> is the largest heading, <h6> is the smallest."),
        ("What goes inside the <head> tag?", "Visible page content", "Metadata and title", "Images", "Paragraphs", "b"),
        ("What is the correct HTML5 doctype?", "<!DOCTYPE HTML5>", "<!DOCTYPE html>", "<doctype html>", "<!html>", "b"),
    ])

    l = add_lesson(db, m.id, 1, "HTML Elements & Tags", "elements-tags",
        """<h2>HTML Elements & Tags</h2>
<p>An HTML element = <strong>start tag</strong> + <strong>content</strong> + <strong>end tag</strong>.</p>
<div class='syntax-box'><code>&lt;tagname&gt; Content goes here &lt;/tagname&gt;</code></div>
<h3>Common HTML Elements</h3>
<table class='info-table'><tr><th>Tag</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>&lt;h1&gt;-&lt;h6&gt;</code></td><td>Headings</td><td><code>&lt;h1&gt;Title&lt;/h1&gt;</code></td></tr>
<tr><td><code>&lt;p&gt;</code></td><td>Paragraph</td><td><code>&lt;p&gt;Text here&lt;/p&gt;</code></td></tr>
<tr><td><code>&lt;a&gt;</code></td><td>Hyperlink</td><td><code>&lt;a href="url"&gt;Link&lt;/a&gt;</code></td></tr>
<tr><td><code>&lt;img&gt;</code></td><td>Image (self-closing)</td><td><code>&lt;img src="pic.jpg" alt="desc"&gt;</code></td></tr>
<tr><td><code>&lt;br&gt;</code></td><td>Line break</td><td><code>Line 1&lt;br&gt;Line 2</code></td></tr>
<tr><td><code>&lt;hr&gt;</code></td><td>Horizontal rule</td><td><code>&lt;hr&gt;</code></td></tr>
<tr><td><code>&lt;strong&gt;</code></td><td>Bold (semantic)</td><td><code>&lt;strong&gt;Important&lt;/strong&gt;</code></td></tr>
<tr><td><code>&lt;em&gt;</code></td><td>Italic (semantic)</td><td><code>&lt;em&gt;Emphasis&lt;/em&gt;</code></td></tr></table>
<div class='concept-box'><h3>Self-Closing Tags</h3>
<p>Some elements have no content: <code>&lt;br&gt;</code>, <code>&lt;img&gt;</code>, <code>&lt;hr&gt;</code>, <code>&lt;input&gt;</code>, <code>&lt;meta&gt;</code></p></div>
<h3>Nesting Elements</h3>
<p>Elements can be nested inside each other, but they must be properly closed in the correct order.</p>""",
        '<h1>Main Heading</h1>\n<h2>Sub Heading</h2>\n<h3>Section Title</h3>\n\n<p>This is a <strong>bold</strong> and <em>italic</em> paragraph.</p>\n<p>Visit <a href="https://google.com" target="_blank">Google</a></p>\n\n<img src="https://via.placeholder.com/300x200" alt="Placeholder Image">\n<hr>\n<p>Line one<br>Line two</p>',
        "Create a webpage with all 6 heading levels, a paragraph with bold and italic text, a link, and an image.",
        "Remember that <img> and <br> are self-closing tags.", "",
        "slide-up", "beginner", 10)

    l = add_lesson(db, m.id, 2, "HTML Attributes", "attributes",
        """<h2>HTML Attributes</h2>
<p>Attributes provide <strong>additional information</strong> about elements. They are always specified in the <strong>start tag</strong>.</p>
<div class='syntax-box'><code>&lt;tag attribute="value"&gt;Content&lt;/tag&gt;</code></div>
<h3>Essential Attributes</h3>
<table class='info-table'><tr><th>Attribute</th><th>Used On</th><th>Purpose</th></tr>
<tr><td><code>href</code></td><td>&lt;a&gt;</td><td>Link destination URL</td></tr>
<tr><td><code>src</code></td><td>&lt;img&gt;, &lt;script&gt;</td><td>Source file path</td></tr>
<tr><td><code>alt</code></td><td>&lt;img&gt;</td><td>Alternative text for accessibility</td></tr>
<tr><td><code>id</code></td><td>Any element</td><td>Unique identifier</td></tr>
<tr><td><code>class</code></td><td>Any element</td><td>CSS class name(s)</td></tr>
<tr><td><code>style</code></td><td>Any element</td><td>Inline CSS styles</td></tr>
<tr><td><code>target</code></td><td>&lt;a&gt;</td><td>Where to open link (_blank = new tab)</td></tr>
<tr><td><code>title</code></td><td>Any element</td><td>Tooltip text on hover</td></tr>
<tr><td><code>lang</code></td><td>&lt;html&gt;</td><td>Page language</td></tr></table>
<div class='concept-box'><h3>💡 Real-World Example</h3>
<p>Amazon product pages use <code>alt</code> attributes on every image so screen readers can describe products to visually impaired users.</p></div>""",
        '<a href="https://github.com" target="_blank" title="Visit GitHub">GitHub</a>\n\n<img src="https://via.placeholder.com/400x200" alt="Beautiful landscape" width="400" height="200">\n\n<p id="intro" class="highlight" style="color: blue;">Styled paragraph</p>\n\n<!-- data attributes for JavaScript -->\n<button data-action="submit" data-id="123">Submit</button>',
        "Create a navigation with 3 links (each opening in a new tab) and an image with proper alt text.",
        "Use target='_blank' to open links in new tabs.", "",
        "fade-in", "beginner", 10)
    add_quiz(db, l.id, "HTML Attributes Quiz", [
        ("Which attribute specifies the URL in a link?", "src", "link", "href", "url", "c"),
        ("What does the alt attribute do on images?", "Changes image size", "Provides alternative text", "Adds a border", "Changes color", "b"),
        ("Which attribute opens a link in a new tab?", 'target="_self"', 'target="_blank"', 'target="_new"', 'new="true"', "b"),
        ("What is the id attribute used for?", "Styling only", "Unique identifier", "Adding links", "Setting color", "b"),
    ])

    l = add_lesson(db, m.id, 3, "Text Formatting & Entities", "text-formatting",
        """<h2>Text Formatting & HTML Entities</h2>
<h3>Text Formatting Tags</h3>
<table class='info-table'><tr><th>Tag</th><th>Effect</th><th>Semantic?</th></tr>
<tr><td><code>&lt;strong&gt;</code></td><td><strong>Bold</strong></td><td>✅ Important text</td></tr>
<tr><td><code>&lt;b&gt;</code></td><td><b>Bold</b></td><td>❌ Just visual</td></tr>
<tr><td><code>&lt;em&gt;</code></td><td><em>Italic</em></td><td>✅ Emphasized text</td></tr>
<tr><td><code>&lt;i&gt;</code></td><td><i>Italic</i></td><td>❌ Just visual</td></tr>
<tr><td><code>&lt;u&gt;</code></td><td><u>Underline</u></td><td>❌ Avoid (looks like links)</td></tr>
<tr><td><code>&lt;s&gt;</code></td><td><s>Strikethrough</s></td><td>❌</td></tr>
<tr><td><code>&lt;mark&gt;</code></td><td><mark>Highlighted</mark></td><td>✅ Marked text</td></tr>
<tr><td><code>&lt;sub&gt;</code></td><td>H<sub>2</sub>O</td><td>✅ Subscript</td></tr>
<tr><td><code>&lt;sup&gt;</code></td><td>x<sup>2</sup></td><td>✅ Superscript</td></tr>
<tr><td><code>&lt;code&gt;</code></td><td><code>Monospace</code></td><td>✅ Code text</td></tr>
<tr><td><code>&lt;pre&gt;</code></td><td>Preformatted</td><td>✅ Preserves whitespace</td></tr></table>
<h3>HTML Entities</h3>
<p>Special characters must be written as entities:</p>
<table class='info-table'><tr><th>Character</th><th>Entity</th><th>Name</th></tr>
<tr><td>&lt;</td><td><code>&amp;lt;</code></td><td>Less than</td></tr>
<tr><td>&gt;</td><td><code>&amp;gt;</code></td><td>Greater than</td></tr>
<tr><td>&amp;</td><td><code>&amp;amp;</code></td><td>Ampersand</td></tr>
<tr><td>&nbsp;</td><td><code>&amp;nbsp;</code></td><td>Non-breaking space</td></tr>
<tr><td>&copy;</td><td><code>&amp;copy;</code></td><td>Copyright</td></tr>
<tr><td>&hearts;</td><td><code>&amp;hearts;</code></td><td>Heart</td></tr></table>""",
        '<p>Water formula: H<sub>2</sub>O</p>\n<p>E = mc<sup>2</sup></p>\n<p><strong>Important:</strong> This is <em>emphasized</em> text.</p>\n<p><mark>Highlighted text</mark> stands out.</p>\n<p>Use <code>console.log()</code> to debug.</p>\n<pre>\n  function hello() {\n    return "world";\n  }\n</pre>\n<p>&copy; 2024 &mdash; Built with &hearts;</p>',
        "Create a chemistry formula page showing H₂O, CO₂, and E=mc² using sub/sup tags.",
        "Use <sub> for subscript and <sup> for superscript.", "",
        "slide-up", "beginner", 10)

    # ─── Module 2: Lists & Tables ───────────────────
    m = add_module(db, c.id, "Lists & Tables", "lists-tables",
                   "Organize data with HTML lists and tables", 1, "📋")

    l = add_lesson(db, m.id, 0, "Ordered & Unordered Lists", "lists",
        """<h2>HTML Lists</h2>
<h3>Unordered List (<code>&lt;ul&gt;</code>)</h3>
<p>Displays items with bullet points. Great for items with no specific order.</p>
<h3>Ordered List (<code>&lt;ol&gt;</code>)</h3>
<p>Displays items with numbers/letters. Used when order matters (steps, rankings).</p>
<h3>Description List (<code>&lt;dl&gt;</code>)</h3>
<p>Pairs of terms and descriptions — like a glossary or FAQ.</p>
<h3>Nested Lists</h3>
<p>Lists can be nested inside each other to create hierarchical structures.</p>
<div class='concept-box'><h3>💡 Real-World Example</h3>
<p>Navigation menus on sites like Amazon use nested unordered lists. The sidebar categories are <code>&lt;ul&gt;</code> elements with nested <code>&lt;ul&gt;</code> sub-menus.</p></div>""",
        '<!-- Unordered List -->\n<h3>Shopping List</h3>\n<ul>\n  <li>Milk</li>\n  <li>Eggs</li>\n  <li>Bread\n    <ul>\n      <li>Whole wheat</li>\n      <li>Sourdough</li>\n    </ul>\n  </li>\n</ul>\n\n<!-- Ordered List -->\n<h3>Recipe Steps</h3>\n<ol type="1">\n  <li>Preheat oven to 350°F</li>\n  <li>Mix ingredients</li>\n  <li>Bake for 30 minutes</li>\n</ol>\n\n<!-- Description List -->\n<h3>Web Technologies</h3>\n<dl>\n  <dt>HTML</dt>\n  <dd>Structure of web pages</dd>\n  <dt>CSS</dt>\n  <dd>Styling and layout</dd>\n  <dt>JavaScript</dt>\n  <dd>Interactivity and logic</dd>\n</dl>',
        "Create a nested list showing a file system structure (folders and files).",
        "Use nested <ul> elements inside <li> items.", "",
        "fade-in", "beginner", 10)

    l = add_lesson(db, m.id, 1, "HTML Tables", "tables",
        """<h2>HTML Tables</h2>
<p>Tables display data in rows and columns using these elements:</p>
<table class='info-table'><tr><th>Tag</th><th>Purpose</th></tr>
<tr><td><code>&lt;table&gt;</code></td><td>Table container</td></tr>
<tr><td><code>&lt;thead&gt;</code></td><td>Table header group</td></tr>
<tr><td><code>&lt;tbody&gt;</code></td><td>Table body group</td></tr>
<tr><td><code>&lt;tfoot&gt;</code></td><td>Table footer group</td></tr>
<tr><td><code>&lt;tr&gt;</code></td><td>Table row</td></tr>
<tr><td><code>&lt;th&gt;</code></td><td>Header cell (bold, centered)</td></tr>
<tr><td><code>&lt;td&gt;</code></td><td>Data cell</td></tr></table>
<h3>Spanning Cells</h3>
<p><code>colspan</code> merges cells horizontally, <code>rowspan</code> merges vertically.</p>
<div class='concept-box'><h3>⚠️ Important Rule</h3>
<p>Tables are for <strong>tabular data only</strong> — NEVER use tables for page layout. Use CSS Grid or Flexbox for layouts.</p></div>""",
        '<table border="1" style="border-collapse: collapse; width: 100%;">\n  <thead>\n    <tr>\n      <th>Name</th>\n      <th>Age</th>\n      <th>City</th>\n      <th>Score</th>\n    </tr>\n  </thead>\n  <tbody>\n    <tr>\n      <td>Alice</td>\n      <td>25</td>\n      <td>New York</td>\n      <td>92</td>\n    </tr>\n    <tr>\n      <td>Bob</td>\n      <td>30</td>\n      <td>London</td>\n      <td>88</td>\n    </tr>\n    <tr>\n      <td>Charlie</td>\n      <td>28</td>\n      <td>Tokyo</td>\n      <td>95</td>\n    </tr>\n  </tbody>\n  <tfoot>\n    <tr>\n      <td colspan="3"><strong>Average</strong></td>\n      <td><strong>91.7</strong></td>\n    </tr>\n  </tfoot>\n</table>',
        "Create a student grades table with Name, Math, Science, English columns and a total row using colspan.",
        "Use <thead>, <tbody>, <tfoot> for proper structure. Use colspan for merged cells.", "",
        "scale-in", "beginner", 15)
    add_quiz(db, l.id, "Tables Quiz", [
        ("Which tag defines a table row?", "<td>", "<tr>", "<th>", "<row>", "b"),
        ("Which attribute merges cells horizontally?", "rowspan", "merge", "colspan", "span", "c"),
        ("Should tables be used for page layout?", "Yes, always", "Only with CSS", "No, use CSS Grid/Flexbox", "Sometimes", "c"),
    ])

    # ─── Module 3: Forms & Input ───────────────────
    m = add_module(db, c.id, "Forms & User Input", "forms",
                   "Build interactive forms to collect user data", 2, "📝")

    l = add_lesson(db, m.id, 0, "Form Basics", "form-basics",
        """<h2>HTML Forms</h2>
<p>Forms collect user input and send it to a server. The <code>&lt;form&gt;</code> element wraps all input fields.</p>
<h3>Form Attributes</h3>
<table class='info-table'><tr><th>Attribute</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>action</code></td><td>Where to send data</td><td><code>"/submit"</code></td></tr>
<tr><td><code>method</code></td><td>HTTP method</td><td><code>"GET"</code> or <code>"POST"</code></td></tr>
<tr><td><code>enctype</code></td><td>Encoding type</td><td><code>"multipart/form-data"</code> for files</td></tr></table>
<h3>GET vs POST</h3>
<ul><li><strong>GET</strong>: Data in URL query string (visible, limited size). For searches.</li>
<li><strong>POST</strong>: Data in request body (hidden, no size limit). For sensitive data.</li></ul>
<div class='concept-box'><h3>💡 Real-World Example</h3>
<p>Google Search uses GET (you see the query in the URL). Login forms use POST (passwords are hidden from the URL).</p></div>""",
        '<form action="/register" method="POST">\n  <div>\n    <label for="name">Full Name:</label>\n    <input type="text" id="name" name="name" placeholder="John Doe" required>\n  </div>\n\n  <div>\n    <label for="email">Email:</label>\n    <input type="email" id="email" name="email" placeholder="john@example.com" required>\n  </div>\n\n  <div>\n    <label for="pass">Password:</label>\n    <input type="password" id="pass" name="password" minlength="8" required>\n  </div>\n\n  <div>\n    <label for="age">Age:</label>\n    <input type="number" id="age" name="age" min="13" max="120">\n  </div>\n\n  <button type="submit">Register</button>\n  <button type="reset">Clear</button>\n</form>',
        "Create a contact form with name, email, subject, message (textarea), and submit button.",
        "Use <label> with matching 'for' and 'id' attributes for accessibility.", "",
        "fade-in", "beginner", 15)

    l = add_lesson(db, m.id, 1, "Input Types & Validation", "input-types",
        """<h2>HTML5 Input Types</h2>
<table class='info-table'><tr><th>Type</th><th>Renders As</th><th>Validation</th></tr>
<tr><td><code>text</code></td><td>Single-line text</td><td>pattern attribute</td></tr>
<tr><td><code>email</code></td><td>Email field</td><td>Auto: must contain @</td></tr>
<tr><td><code>password</code></td><td>Hidden text</td><td>minlength</td></tr>
<tr><td><code>number</code></td><td>Numeric spinner</td><td>min, max, step</td></tr>
<tr><td><code>tel</code></td><td>Phone number</td><td>pattern</td></tr>
<tr><td><code>url</code></td><td>URL field</td><td>Auto: must be valid URL</td></tr>
<tr><td><code>date</code></td><td>Date picker</td><td>min, max</td></tr>
<tr><td><code>time</code></td><td>Time picker</td><td>—</td></tr>
<tr><td><code>color</code></td><td>Color picker</td><td>—</td></tr>
<tr><td><code>range</code></td><td>Slider</td><td>min, max, step</td></tr>
<tr><td><code>file</code></td><td>File upload</td><td>accept</td></tr>
<tr><td><code>checkbox</code></td><td>Checkbox</td><td>required</td></tr>
<tr><td><code>radio</code></td><td>Radio button</td><td>Same name = group</td></tr>
<tr><td><code>hidden</code></td><td>Not visible</td><td>Sends data silently</td></tr></table>
<h3>Validation Attributes</h3>
<ul><li><code>required</code> — field must be filled</li>
<li><code>minlength</code> / <code>maxlength</code></li>
<li><code>min</code> / <code>max</code> — for numbers/dates</li>
<li><code>pattern</code> — regex validation</li>
<li><code>placeholder</code> — hint text</li></ul>""",
        '<form>\n  <input type="text" placeholder="Username" required minlength="3" maxlength="20">\n  <input type="email" placeholder="Email" required>\n  <input type="password" placeholder="Password" required minlength="8"\n         pattern="(?=.*\\d)(?=.*[a-z])(?=.*[A-Z]).{8,}"\n         title="Must contain uppercase, lowercase, and number">\n  <input type="tel" placeholder="Phone" pattern="[0-9]{10}" title="10 digit number">\n  <input type="date" min="2000-01-01" max="2030-12-31">\n  <input type="number" min="0" max="100" step="5" value="50">\n  <input type="range" min="0" max="100" oninput="this.nextSibling.textContent=this.value"> 50\n  <input type="color" value="#6C63FF">\n  <input type="file" accept="image/*">\n\n  <fieldset>\n    <legend>Gender:</legend>\n    <label><input type="radio" name="gender" value="male"> Male</label>\n    <label><input type="radio" name="gender" value="female"> Female</label>\n  </fieldset>\n\n  <label><input type="checkbox" required> I agree to terms</label>\n  <button type="submit">Submit</button>\n</form>',
        "Create a job application form with all common input types.",
        "Use fieldset and legend to group related inputs.", "",
        "slide-up", "intermediate", 15)
    add_quiz(db, l.id, "Forms Quiz", [
        ("Which input type creates a date picker?", "calendar", "datetime", "date", "picker", "c"),
        ("Which attribute makes a field mandatory?", "mandatory", "needed", "required", "must", "c"),
        ("How do you group radio buttons?", "Same id", "Same class", "Same name", "Same value", "c"),
        ("Which method sends data in the URL?", "POST", "GET", "PUT", "SEND", "b"),
    ])

    l = add_lesson(db, m.id, 2, "Select, Textarea & Datalist", "select-textarea",
        """<h2>Advanced Form Elements</h2>
<h3>&lt;select&gt; — Dropdown Menu</h3>
<p>Provides a list of options in a dropdown. Use <code>&lt;optgroup&gt;</code> to organize options.</p>
<h3>&lt;textarea&gt; — Multi-line Text</h3>
<p>For longer text input like comments, descriptions, or messages.</p>
<h3>&lt;datalist&gt; — Autocomplete Suggestions</h3>
<p>Provides suggestions while typing — like Google's search suggestions.</p>
<div class='concept-box'><h3>💡 Real-World Example</h3>
<p>Amazon uses <code>&lt;datalist&gt;</code>-like functionality for search suggestions, and <code>&lt;select&gt;</code> for country/state dropdowns during checkout.</p></div>""",
        '<label for="country">Country:</label>\n<select id="country" name="country">\n  <optgroup label="Asia">\n    <option value="IN">India</option>\n    <option value="JP">Japan</option>\n    <option value="CN">China</option>\n  </optgroup>\n  <optgroup label="Europe">\n    <option value="UK">United Kingdom</option>\n    <option value="DE">Germany</option>\n    <option value="FR">France</option>\n  </optgroup>\n</select>\n\n<label for="bio">Bio:</label>\n<textarea id="bio" name="bio" rows="5" cols="40" maxlength="500"\n  placeholder="Tell us about yourself..."></textarea>\n\n<label for="lang">Programming Language:</label>\n<input list="languages" id="lang" name="lang">\n<datalist id="languages">\n  <option value="Python">\n  <option value="JavaScript">\n  <option value="Java">\n  <option value="C++">\n  <option value="Go">\n</datalist>',
        "Create a survey form with a dropdown for department, textarea for feedback, and datalist for skills.",
        "Connect datalist to input using the list attribute matching the datalist id.", "",
        "fade-in", "intermediate", 15)

    # ─── Module 4: Media & Embedding ───────────────────
    m = add_module(db, c.id, "Media & Embedding", "media",
                   "Images, audio, video, iframes, and canvas", 3, "🎬")

    l = add_lesson(db, m.id, 0, "Images & Figures", "images",
        """<h2>Images in HTML</h2>
<h3>The &lt;img&gt; Tag</h3>
<p>Self-closing tag that embeds an image. Always include <code>alt</code> for accessibility.</p>
<h3>Image Formats</h3>
<table class='info-table'><tr><th>Format</th><th>Best For</th><th>Features</th></tr>
<tr><td>JPEG</td><td>Photos</td><td>Lossy compression, small size</td></tr>
<tr><td>PNG</td><td>Graphics, logos</td><td>Lossless, supports transparency</td></tr>
<tr><td>WebP</td><td>Everything</td><td>Best compression, modern format</td></tr>
<tr><td>SVG</td><td>Icons, logos</td><td>Vector (scales infinitely)</td></tr>
<tr><td>GIF</td><td>Simple animations</td><td>256 colors only</td></tr></table>
<h3>&lt;figure&gt; and &lt;figcaption&gt;</h3>
<p>Semantic wrapper for images with captions.</p>
<h3>Responsive Images</h3>
<p>Use <code>srcset</code> and <code>sizes</code> to serve different images based on screen size.</p>""",
        '<img src="https://via.placeholder.com/400x300" alt="Mountain landscape"\n     width="400" height="300" loading="lazy">\n\n<figure>\n  <img src="https://via.placeholder.com/600x400" alt="Team photo"\n       style="border-radius: 8px;">\n  <figcaption>Our development team at the 2024 conference</figcaption>\n</figure>\n\n<!-- Responsive image -->\n<picture>\n  <source media="(max-width: 600px)" srcset="small.webp">\n  <source media="(max-width: 1200px)" srcset="medium.webp">\n  <img src="large.webp" alt="Responsive image">\n</picture>',
        "Create an image gallery with 4 images using figure/figcaption tags.",
        "Use loading='lazy' for performance. Always include meaningful alt text.", "",
        "fade-in", "beginner", 10)

    l = add_lesson(db, m.id, 1, "Audio, Video & Iframe", "audio-video",
        """<h2>Multimedia in HTML</h2>
<h3>&lt;video&gt; Element</h3>
<p>Embeds video with native browser controls. Supports multiple formats for cross-browser compatibility.</p>
<h3>&lt;audio&gt; Element</h3>
<p>Embeds audio files with a built-in player.</p>
<h3>&lt;iframe&gt; Element</h3>
<p>Embeds external content: YouTube videos, Google Maps, other websites.</p>
<div class='concept-box'><h3>⚠️ Security Note</h3>
<p>Always use the <code>sandbox</code> attribute on iframes to restrict what embedded content can do. This prevents the embedded page from running malicious scripts.</p></div>""",
        '<h3>Video Player</h3>\n<video width="640" height="360" controls poster="thumbnail.jpg"\n       preload="metadata">\n  <source src="video.mp4" type="video/mp4">\n  <source src="video.webm" type="video/webm">\n  Your browser does not support the video tag.\n</video>\n\n<h3>Audio Player</h3>\n<audio controls>\n  <source src="song.mp3" type="audio/mpeg">\n  <source src="song.ogg" type="audio/ogg">\n  Your browser does not support audio.\n</audio>\n\n<h3>YouTube Embed</h3>\n<iframe width="560" height="315"\n  src="https://www.youtube.com/embed/dQw4w9WgXcQ"\n  title="YouTube video"\n  frameborder="0"\n  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"\n  allowfullscreen\n  sandbox="allow-scripts allow-same-origin">\n</iframe>\n\n<h3>Google Maps</h3>\n<iframe src="https://maps.google.com/maps?q=New+York&output=embed"\n  width="600" height="300" loading="lazy"></iframe>',
        "Create a media page with a video player and a YouTube embed.",
        "Include fallback text inside <video> for unsupported browsers.", "",
        "slide-up", "intermediate", 15)

    # ─── Module 5: Semantic HTML & Accessibility ───────────────────
    m = add_module(db, c.id, "Semantic HTML & Accessibility", "semantic",
                   "Write meaningful, accessible HTML5", 4, "♿")

    l = add_lesson(db, m.id, 0, "Semantic Elements", "semantic-elements",
        """<h2>Semantic HTML5 Elements</h2>
<p>Semantic elements clearly describe their <strong>meaning</strong> to both the browser and developer.</p>
<h3>Page Structure Elements</h3>
<table class='info-table'><tr><th>Element</th><th>Purpose</th><th>Use Case</th></tr>
<tr><td><code>&lt;header&gt;</code></td><td>Page/section header</td><td>Logo, nav, title</td></tr>
<tr><td><code>&lt;nav&gt;</code></td><td>Navigation</td><td>Main menu, breadcrumbs</td></tr>
<tr><td><code>&lt;main&gt;</code></td><td>Main content</td><td>Only ONE per page</td></tr>
<tr><td><code>&lt;article&gt;</code></td><td>Independent content</td><td>Blog post, news article</td></tr>
<tr><td><code>&lt;section&gt;</code></td><td>Thematic grouping</td><td>Chapter, tab panel</td></tr>
<tr><td><code>&lt;aside&gt;</code></td><td>Sidebar content</td><td>Related links, ads</td></tr>
<tr><td><code>&lt;footer&gt;</code></td><td>Page/section footer</td><td>Copyright, links</td></tr>
<tr><td><code>&lt;figure&gt;</code></td><td>Self-contained media</td><td>Image + caption</td></tr>
<tr><td><code>&lt;details&gt;</code></td><td>Expandable content</td><td>FAQ, accordion</td></tr>
<tr><td><code>&lt;time&gt;</code></td><td>Date/time</td><td>Published date</td></tr></table>
<div class='concept-box'><h3>Why Semantic HTML?</h3>
<p>✅ Better SEO (Google understands your content)<br>✅ Screen reader accessibility<br>✅ Cleaner, maintainable code<br>✅ Browser features (Reader Mode)</p></div>""",
        '<header>\n  <nav>\n    <a href="/">Home</a>\n    <a href="/blog">Blog</a>\n    <a href="/about">About</a>\n  </nav>\n</header>\n\n<main>\n  <article>\n    <h1>Understanding Semantic HTML</h1>\n    <time datetime="2024-01-15">January 15, 2024</time>\n    <section>\n      <h2>Introduction</h2>\n      <p>Semantic HTML gives meaning to your content...</p>\n    </section>\n    <section>\n      <h2>Benefits</h2>\n      <p>Better SEO, accessibility, and maintainability.</p>\n    </section>\n  </article>\n\n  <aside>\n    <h3>Related Articles</h3>\n    <ul>\n      <li><a href="#">CSS Best Practices</a></li>\n      <li><a href="#">JavaScript Tips</a></li>\n    </ul>\n  </aside>\n</main>\n\n<footer>\n  <p>&copy; 2024 My Blog. All rights reserved.</p>\n  <nav>\n    <a href="/privacy">Privacy</a>\n    <a href="/terms">Terms</a>\n  </nav>\n</footer>',
        "Rebuild a blog page using only semantic elements (no plain <div> for structure).",
        "Use <article> for each blog post, <nav> for menus, <aside> for sidebar.", "",
        "scale-in", "intermediate", 15)
    add_quiz(db, l.id, "Semantic HTML Quiz", [
        ("Which element represents the main content?", "<content>", "<body>", "<main>", "<section>", "c"),
        ("How many <main> elements should a page have?", "As many as needed", "One", "Two", "None", "b"),
        ("Which element is best for a blog post?", "<div>", "<section>", "<article>", "<post>", "c"),
        ("Which element replaces div for navigation?", "<menu>", "<nav>", "<links>", "<navbar>", "b"),
    ])

    l = add_lesson(db, m.id, 1, "Accessibility (a11y) Best Practices", "accessibility",
        """<h2>Web Accessibility (a11y)</h2>
<p>Accessibility ensures websites work for <strong>everyone</strong>, including people with disabilities.</p>
<h3>ARIA Attributes</h3>
<table class='info-table'><tr><th>Attribute</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>role</code></td><td>Define element role</td><td><code>role="alert"</code></td></tr>
<tr><td><code>aria-label</code></td><td>Accessible name</td><td><code>aria-label="Close"</code></td></tr>
<tr><td><code>aria-hidden</code></td><td>Hide from screen readers</td><td><code>aria-hidden="true"</code></td></tr>
<tr><td><code>aria-required</code></td><td>Mark required fields</td><td><code>aria-required="true"</code></td></tr>
<tr><td><code>aria-live</code></td><td>Announce dynamic changes</td><td><code>aria-live="polite"</code></td></tr></table>
<h3>Accessibility Checklist</h3>
<ul><li>✅ All images have descriptive <code>alt</code> text</li>
<li>✅ Forms use <code>&lt;label&gt;</code> linked to inputs</li>
<li>✅ Color contrast ratio ≥ 4.5:1</li>
<li>✅ Keyboard navigation works (Tab, Enter, Escape)</li>
<li>✅ Heading hierarchy is logical (h1 → h2 → h3)</li>
<li>✅ Focus styles are visible</li>
<li>✅ Skip navigation link exists</li></ul>""",
        '<a href="#main-content" class="skip-link">Skip to main content</a>\n\n<nav aria-label="Main navigation">\n  <ul>\n    <li><a href="/" aria-current="page">Home</a></li>\n    <li><a href="/about">About</a></li>\n  </ul>\n</nav>\n\n<main id="main-content">\n  <img src="chart.png" alt="Bar chart showing sales growth of 25% in Q4 2024">\n\n  <form>\n    <label for="search">Search:</label>\n    <input type="search" id="search" aria-describedby="search-help">\n    <span id="search-help">Enter keywords to search articles</span>\n  </form>\n\n  <button aria-label="Close dialog" onclick="closeModal()">\n    <span aria-hidden="true">&times;</span>\n  </button>\n\n  <div role="alert" aria-live="assertive" id="notification">\n    Form submitted successfully!\n  </div>\n</main>',
        "Add ARIA attributes and proper accessibility features to an existing contact form.",
        "Use aria-label, aria-describedby, and proper label elements.", "",
        "fade-in", "advanced", 20)

    # ─── Module 6: HTML5 APIs & Meta ───────────────────
    m = add_module(db, c.id, "HTML5 APIs & SEO", "html5-apis",
                   "Modern HTML5 features and SEO best practices", 5, "🚀")

    l = add_lesson(db, m.id, 0, "Meta Tags & SEO", "meta-seo",
        """<h2>Meta Tags & SEO Optimization</h2>
<p>Meta tags provide metadata about the page to browsers and search engines.</p>
<h3>Essential Meta Tags</h3>
<table class='info-table'><tr><th>Meta Tag</th><th>Purpose</th></tr>
<tr><td><code>charset</code></td><td>Character encoding (always UTF-8)</td></tr>
<tr><td><code>viewport</code></td><td>Responsive design on mobile</td></tr>
<tr><td><code>description</code></td><td>Page description for search results</td></tr>
<tr><td><code>keywords</code></td><td>SEO keywords (less important now)</td></tr>
<tr><td><code>author</code></td><td>Page author</td></tr>
<tr><td><code>robots</code></td><td>Search engine indexing instructions</td></tr></table>
<h3>Open Graph (Social Media)</h3>
<p>Controls how your page appears when shared on Facebook, Twitter, LinkedIn.</p>
<div class='concept-box'><h3>💡 SEO Best Practices</h3>
<p>1. Use one <code>&lt;h1&gt;</code> per page<br>2. Write descriptive title tags (50-60 chars)<br>3. Write compelling meta descriptions (150-160 chars)<br>4. Use semantic HTML throughout</p></div>""",
        '<head>\n  <meta charset="UTF-8">\n  <meta name="viewport" content="width=device-width, initial-scale=1.0">\n  <meta name="description" content="Learn HTML, CSS, JavaScript and Python with interactive lessons and real-time coding examples.">\n  <meta name="keywords" content="HTML, CSS, JavaScript, Python, learn programming">\n  <meta name="author" content="LearnCode">\n  <meta name="robots" content="index, follow">\n\n  <!-- Open Graph -->\n  <meta property="og:title" content="LearnCode - Interactive Programming">\n  <meta property="og:description" content="Master coding with animated lessons">\n  <meta property="og:image" content="https://example.com/og-image.jpg">\n  <meta property="og:url" content="https://learncode.com">\n  <meta property="og:type" content="website">\n\n  <!-- Twitter Card -->\n  <meta name="twitter:card" content="summary_large_image">\n  <meta name="twitter:title" content="LearnCode">\n  <meta name="twitter:description" content="Learn programming interactively">\n\n  <title>LearnCode — Learn Programming Interactively</title>\n  <link rel="canonical" href="https://learncode.com">\n  <link rel="icon" type="image/png" href="/favicon.png">\n</head>',
        "Write a complete <head> section with all meta tags for a portfolio website.",
        "Include charset, viewport, description, Open Graph, and Twitter Card meta tags.", "",
        "fade-in", "intermediate", 15)

    l = add_lesson(db, m.id, 1, "Local Storage & Data Attributes", "storage-data",
        """<h2>HTML5 Web Storage & Data Attributes</h2>
<h3>Web Storage API</h3>
<p>Store data in the browser without cookies:</p>
<ul><li><code>localStorage</code> — persistent (survives browser close)</li>
<li><code>sessionStorage</code> — temporary (cleared when tab closes)</li></ul>
<h3>Custom Data Attributes</h3>
<p>Store custom data on HTML elements using <code>data-*</code> attributes. Access them in JavaScript with <code>element.dataset</code>.</p>
<div class='concept-box'><h3>💡 Real-World Example</h3>
<p>E-commerce sites store cart data in localStorage so items persist between visits. Data attributes store product IDs on "Add to Cart" buttons.</p></div>""",
        '<!-- Data Attributes -->\n<div class="product"\n     data-id="42"\n     data-price="29.99"\n     data-category="electronics">\n  <h3>Wireless Mouse</h3>\n  <button onclick="addToCart(this.parentElement.dataset)">Add to Cart</button>\n</div>\n\n<script>\n// LocalStorage\nlocalStorage.setItem("theme", "dark");\nconst theme = localStorage.getItem("theme");\nconsole.log(theme); // "dark"\n\n// Store object\nconst user = { name: "Alice", level: 5 };\nlocalStorage.setItem("user", JSON.stringify(user));\nconst saved = JSON.parse(localStorage.getItem("user"));\n\n// Data attributes\nfunction addToCart(dataset) {\n  console.log(`Adding product ${dataset.id} - $${dataset.price}`);\n}\n</script>',
        "Create a to-do list that saves items to localStorage and loads them on page refresh.",
        "Use JSON.stringify to save arrays to localStorage.", "",
        "slide-up", "advanced", 20)

    return c
