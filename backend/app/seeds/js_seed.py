"""JavaScript Course — Comprehensive seed data (GeeksforGeeks-style)."""
from ..models.course import Course
from .helpers import add_module, add_lesson, add_quiz


def seed_javascript(db):
    c = Course(title="JavaScript — Dynamic Web", slug="javascript", icon="⚡", color="#F7DF1E",
               description="Learn JavaScript from variables to async/await. Build interactive, dynamic web applications with real-world examples.",
               difficulty="Beginner to Advanced", estimated_hours=40)
    db.add(c); db.flush()

    # ─── Module 1: JS Basics ───────────────────
    m = add_module(db, c.id, "JavaScript Fundamentals", "fundamentals",
                   "Variables, data types, operators, and type conversion", 0, "📦")

    l = add_lesson(db, m.id, 0, "Variables & Data Types", "variables",
        """<h2>JavaScript Variables & Data Types</h2>
<h3>Declaring Variables</h3>
<table class='info-table'><tr><th>Keyword</th><th>Scope</th><th>Reassign?</th><th>Redeclare?</th><th>Hoisted?</th></tr>
<tr><td><code>let</code></td><td>Block</td><td>✅</td><td>❌</td><td>❌ (TDZ)</td></tr>
<tr><td><code>const</code></td><td>Block</td><td>❌</td><td>❌</td><td>❌ (TDZ)</td></tr>
<tr><td><code>var</code></td><td>Function</td><td>✅</td><td>✅</td><td>✅ (undefined)</td></tr></table>
<h3>Primitive Data Types</h3>
<table class='info-table'><tr><th>Type</th><th>Example</th><th>typeof</th></tr>
<tr><td>String</td><td><code>"Hello"</code>, <code>'World'</code>, <code>`Template`</code></td><td>"string"</td></tr>
<tr><td>Number</td><td><code>42</code>, <code>3.14</code>, <code>NaN</code>, <code>Infinity</code></td><td>"number"</td></tr>
<tr><td>Boolean</td><td><code>true</code>, <code>false</code></td><td>"boolean"</td></tr>
<tr><td>null</td><td><code>null</code></td><td>"object" (bug!)</td></tr>
<tr><td>undefined</td><td><code>undefined</code></td><td>"undefined"</td></tr>
<tr><td>Symbol</td><td><code>Symbol("id")</code></td><td>"symbol"</td></tr>
<tr><td>BigInt</td><td><code>9007199254740991n</code></td><td>"bigint"</td></tr></table>
<h3>Reference Types</h3>
<p>Objects, Arrays, Functions — stored by reference, not value.</p>
<div class='concept-box'><h3>💡 Real-World Analogy</h3>
<p><code>const</code> is like a permanent label on a box — you can change the contents but not the label itself. A const object can still be modified!</p></div>""",
        '// Variable declarations\nlet name = "JavaScript";\nconst pi = 3.14159;\nlet isAwesome = true;\n\n// Arrays and Objects\nconst skills = ["HTML", "CSS", "JS"];\nconst person = { name: "Alice", age: 25, skills: ["React", "Node"] };\n\n// Template literals\nconsole.log(`${name} has ${skills.length} related skills`);\n\n// Type checking\nconsole.log(typeof name);       // "string"\nconsole.log(typeof 42);         // "number"\nconsole.log(typeof null);       // "object" (known JS bug!)\nconsole.log(typeof undefined);  // "undefined"\nconsole.log(Array.isArray(skills)); // true\n\n// Destructuring\nconst { name: n, age } = person;\nconst [first, ...rest] = skills;\nconsole.log(n, age);      // "Alice" 25\nconsole.log(first, rest); // "HTML" ["CSS", "JS"]',
        "Create variables for a user profile (name, age, email, hobbies array, address object) and log them.",
        "Use const for values that won't change, let for those that will.", "",
        "fade-in", "beginner", 10)
    add_quiz(db, l.id, "JS Variables Quiz", [
        ("Which keyword declares a constant?", "var", "let", "const", "define", "c"),
        ("What is typeof null?", "null", "undefined", "object", "boolean", "c",
         "typeof null returns 'object' — this is a known JS bug from the first version."),
        ("Which is NOT a JS primitive type?", "string", "boolean", "array", "symbol", "c"),
        ("Can you modify properties of a const object?", "Yes", "No", "Only in strict mode", "Only arrays", "a"),
    ])

    l = add_lesson(db, m.id, 1, "Operators & Type Conversion", "operators",
        """<h2>JavaScript Operators</h2>
<h3>Comparison Operators</h3>
<table class='info-table'><tr><th>Operator</th><th>Name</th><th>Example</th></tr>
<tr><td><code>==</code></td><td>Loose equality (type coercion)</td><td><code>"5" == 5</code> → true</td></tr>
<tr><td><code>===</code></td><td>Strict equality (no coercion)</td><td><code>"5" === 5</code> → false</td></tr>
<tr><td><code>!=</code></td><td>Loose inequality</td><td><code>"5" != 5</code> → false</td></tr>
<tr><td><code>!==</code></td><td>Strict inequality</td><td><code>"5" !== 5</code> → true</td></tr></table>
<h3>Nullish Coalescing & Optional Chaining</h3>
<ul><li><code>??</code> — returns right side if left is null/undefined</li>
<li><code>?.</code> — safe property access (won't throw if null)</li></ul>
<h3>Type Conversion</h3>
<p>JavaScript automatically converts types in many situations (type coercion). Use explicit conversion for clarity.</p>
<div class='concept-box'><h3>⚠️ Always use === not ==</h3>
<p><code>==</code> performs type coercion which leads to confusing results: <code>0 == ""</code> is true, <code>null == undefined</code> is true!</p></div>""",
        '// === vs ==\nconsole.log(5 === "5");     // false (different types)\nconsole.log(5 == "5");      // true (coercion!)\nconsole.log(null == undefined); // true\nconsole.log(null === undefined); // false\n\n// Nullish coalescing (??)\nconst username = null;\nconst displayName = username ?? "Anonymous";\nconsole.log(displayName); // "Anonymous"\n\n// Optional chaining (?.)\nconst user = { profile: { avatar: "pic.jpg" } };\nconsole.log(user?.profile?.avatar); // "pic.jpg"\nconsole.log(user?.settings?.theme); // undefined (no error!)\n\n// Type conversion\nconsole.log(Number("42"));    // 42\nconsole.log(String(42));      // "42"\nconsole.log(Boolean(""));     // false\nconsole.log(Boolean("hello")); // true\nConsole.log(parseInt("42px")); // 42\nconsole.log(+"42");           // 42 (unary + converts to number)\n\n// Truthy/Falsy\n// Falsy: false, 0, "", null, undefined, NaN\n// Truthy: everything else (including [], {}, "0")',
        "Write a function that safely accesses nested properties using optional chaining.",
        "Use ?. for safe property access and ?? for default values.", "",
        "slide-up", "beginner", 15)

    # ─── Module 2: Control Flow ───────────────────
    m = add_module(db, c.id, "Control Flow", "control-flow",
                   "Conditionals, loops, and iteration", 1, "🔀")

    l = add_lesson(db, m.id, 0, "Conditionals", "conditionals",
        """<h2>JavaScript Conditionals</h2>
<h3>if / else if / else</h3>
<p>Execute code based on boolean conditions.</p>
<h3>switch Statement</h3>
<p>Multiple equality checks against a single value.</p>
<h3>Ternary Operator</h3>
<p>Shorthand: <code>condition ? valueIfTrue : valueIfFalse</code></p>
<div class='concept-box'><h3>💡 Real-World Example</h3>
<p>Netflix uses conditionals to determine which content to show based on user's subscription tier, age rating preferences, and viewing history.</p></div>""",
        '// if/else\nconst score = 85;\nlet grade;\n\nif (score >= 90) {\n  grade = "A";\n} else if (score >= 80) {\n  grade = "B";\n} else if (score >= 70) {\n  grade = "C";\n} else {\n  grade = "F";\n}\nconsole.log(`Score: ${score}, Grade: ${grade}`);\n\n// Ternary\nconst status = score >= 60 ? "Pass" : "Fail";\n\n// switch\nconst day = new Date().getDay();\nswitch (day) {\n  case 0: case 6:\n    console.log("Weekend! 🎉");\n    break;\n  case 5:\n    console.log("TGIF! 🎊");\n    break;\n  default:\n    console.log("Weekday 💼");\n}\n\n// Logical operators for short-circuit\nconst user = null;\nconst name = user && user.name; // undefined (no error)\nconst displayName = name || "Guest"; // "Guest"',
        "Write a function that takes a number and returns whether it's positive, negative, or zero. Include edge cases.",
        "Use if/else or ternary. Consider NaN and Infinity as edge cases.", "",
        "fade-in", "beginner", 10)

    l = add_lesson(db, m.id, 1, "Loops & Iteration", "loops",
        """<h2>JavaScript Loops</h2>
<table class='info-table'><tr><th>Loop</th><th>Best For</th><th>Syntax</th></tr>
<tr><td><code>for</code></td><td>Known number of iterations</td><td><code>for (let i = 0; i < n; i++)</code></td></tr>
<tr><td><code>while</code></td><td>Unknown iterations</td><td><code>while (condition)</code></td></tr>
<tr><td><code>do...while</code></td><td>Run at least once</td><td><code>do { } while (condition)</code></td></tr>
<tr><td><code>for...of</code></td><td>Iterating arrays/strings</td><td><code>for (const item of array)</code></td></tr>
<tr><td><code>for...in</code></td><td>Object properties</td><td><code>for (const key in object)</code></td></tr>
<tr><td><code>forEach</code></td><td>Array method (no break)</td><td><code>array.forEach(fn)</code></td></tr></table>
<div class='concept-box'><h3>⚠️ Common Mistake</h3>
<p>Don't use <code>for...in</code> for arrays — it iterates keys (indices), not values, and includes prototype properties. Use <code>for...of</code> instead.</p></div>""",
        '// for loop\nfor (let i = 1; i <= 5; i++) {\n  console.log(`Count: ${i}`);\n}\n\n// for...of (arrays)\nconst fruits = ["apple", "banana", "cherry"];\nfor (const fruit of fruits) {\n  console.log(fruit);\n}\n\n// for...in (objects)\nconst user = { name: "Alice", age: 25, city: "NYC" };\nfor (const key in user) {\n  console.log(`${key}: ${user[key]}`);\n}\n\n// forEach\nfruits.forEach((fruit, index) => {\n  console.log(`${index + 1}. ${fruit}`);\n});\n\n// while loop\nlet guess;\nlet attempts = 0;\nconst target = 7;\nwhile (guess !== target && attempts < 10) {\n  guess = Math.floor(Math.random() * 10) + 1;\n  attempts++;\n}\nconsole.log(`Found ${target} in ${attempts} attempts`);\n\n// break and continue\nfor (let i = 0; i < 100; i++) {\n  if (i % 2 !== 0) continue; // skip odd\n  if (i > 20) break;         // stop at 20\n  console.log(i);\n}',
        "Write a FizzBuzz program for numbers 1-100 using a for loop.",
        "Use modulo (%) to check divisibility. FizzBuzz = divisible by both 3 and 5.", "",
        "slide-up", "beginner", 15)
    add_quiz(db, l.id, "Loops Quiz", [
        ("Which loop is best for iterating arrays?", "for...in", "for...of", "while", "do...while", "b"),
        ("What does 'continue' do in a loop?", "Exits the loop", "Skips to next iteration", "Pauses the loop", "Restarts from beginning", "b"),
        ("Which loop runs at least once?", "for", "while", "do...while", "for...of", "c"),
    ])

    # ─── Module 3: Functions ───────────────────
    m = add_module(db, c.id, "Functions & Scope", "functions",
                   "Function declarations, closures, and higher-order functions", 2, "⚙️")

    l = add_lesson(db, m.id, 0, "Functions & Arrow Functions", "function-basics",
        """<h2>JavaScript Functions</h2>
<h3>Function Declaration vs Expression</h3>
<ul><li><strong>Declaration</strong>: hoisted, available before defined</li>
<li><strong>Expression</strong>: NOT hoisted, assigned to variable</li>
<li><strong>Arrow</strong>: shorthand, no own <code>this</code></li></ul>
<h3>Default & Rest Parameters</h3>
<p>Set defaults: <code>function greet(name = "World")</code><br>
Collect extras: <code>function sum(...nums)</code></p>
<div class='concept-box'><h3>💡 When to Use Arrow Functions</h3>
<p>Use arrows for callbacks and short functions. Use declarations for main functions (they're hoisted and have clearer stack traces).</p></div>""",
        '// Function declaration (hoisted)\nfunction greet(name) {\n  return `Hello, ${name}!`;\n}\n\n// Function expression (not hoisted)\nconst add = function(a, b) {\n  return a + b;\n};\n\n// Arrow function\nconst multiply = (a, b) => a * b;\nconst square = x => x * x;\nconst getUser = () => ({ name: "Alice", age: 25 });\n\n// Default parameters\nconst power = (base, exp = 2) => base ** exp;\nconsole.log(power(3));    // 9\nconsole.log(power(3, 3)); // 27\n\n// Rest parameters\nconst sum = (...nums) => nums.reduce((a, b) => a + b, 0);\nconsole.log(sum(1, 2, 3, 4, 5)); // 15\n\n// Immediately Invoked (IIFE)\n(function() {\n  const secret = "hidden";\n  console.log("IIFE runs immediately!");\n})();\n\n// Higher-order function\nfunction repeat(fn, times) {\n  for (let i = 0; i < times; i++) fn(i);\n}\nrepeat(i => console.log(`Iteration ${i}`), 3);',
        "Write an arrow function that calculates the area of a circle given its radius. Use default value of 1.",
        "Area = π × r². Use Math.PI for π.", "",
        "fade-in", "beginner", 15)

    l = add_lesson(db, m.id, 1, "Closures & Scope", "closures",
        """<h2>Scope & Closures</h2>
<h3>Scope Chain</h3>
<ul><li><strong>Global scope</strong> — accessible everywhere</li>
<li><strong>Function scope</strong> — inside a function only</li>
<li><strong>Block scope</strong> — inside {} with let/const</li></ul>
<h3>Closures</h3>
<p>A closure is a function that "remembers" variables from its outer scope even after the outer function has returned.</p>
<div class='concept-box'><h3>💡 Real-World Uses of Closures</h3>
<ul><li>Data privacy (module pattern)</li>
<li>Function factories</li>
<li>Event handlers with preserved state</li>
<li>Memoization / caching</li></ul></div>""",
        '// Closure example\nfunction createCounter() {\n  let count = 0; // private variable\n  return {\n    increment: () => ++count,\n    decrement: () => --count,\n    getCount: () => count,\n  };\n}\n\nconst counter = createCounter();\nconsole.log(counter.increment()); // 1\nconsole.log(counter.increment()); // 2\nconsole.log(counter.getCount());  // 2\n// count is inaccessible directly — data privacy!\n\n// Function factory\nfunction createMultiplier(factor) {\n  return (num) => num * factor;\n}\n\nconst double = createMultiplier(2);\nconst triple = createMultiplier(3);\nconsole.log(double(5)); // 10\nconsole.log(triple(5)); // 15\n\n// Memoization with closure\nfunction memoize(fn) {\n  const cache = {};\n  return function(...args) {\n    const key = JSON.stringify(args);\n    if (cache[key] !== undefined) return cache[key];\n    cache[key] = fn(...args);\n    return cache[key];\n  };\n}\n\nconst expensiveCalc = memoize((n) => {\n  console.log("Computing...");\n  return n * n;\n});\nconsole.log(expensiveCalc(5)); // "Computing..." 25\nconsole.log(expensiveCalc(5)); // 25 (cached!)',
        "Create a 'bankAccount' function using closures with deposit, withdraw, and balance methods.",
        "Use a closure to keep the balance private. Only expose methods to modify it.", "",
        "scale-in", "intermediate", 20)

    # ─── Module 4: Arrays & Objects ───────────────────
    m = add_module(db, c.id, "Arrays & Objects", "arrays-objects",
                   "Array methods, object manipulation, and destructuring", 3, "📊")

    l = add_lesson(db, m.id, 0, "Array Methods", "array-methods",
        """<h2>JavaScript Array Methods</h2>
<h3>Mutating Methods (modify original)</h3>
<table class='info-table'><tr><th>Method</th><th>Purpose</th><th>Returns</th></tr>
<tr><td><code>push()</code></td><td>Add to end</td><td>New length</td></tr>
<tr><td><code>pop()</code></td><td>Remove from end</td><td>Removed element</td></tr>
<tr><td><code>unshift()</code></td><td>Add to beginning</td><td>New length</td></tr>
<tr><td><code>shift()</code></td><td>Remove from beginning</td><td>Removed element</td></tr>
<tr><td><code>splice()</code></td><td>Add/remove at index</td><td>Removed elements</td></tr>
<tr><td><code>sort()</code></td><td>Sort in place</td><td>Sorted array</td></tr>
<tr><td><code>reverse()</code></td><td>Reverse in place</td><td>Reversed array</td></tr></table>
<h3>Non-Mutating Methods (return new array)</h3>
<table class='info-table'><tr><th>Method</th><th>Purpose</th></tr>
<tr><td><code>map()</code></td><td>Transform each element</td></tr>
<tr><td><code>filter()</code></td><td>Keep elements matching condition</td></tr>
<tr><td><code>reduce()</code></td><td>Accumulate to single value</td></tr>
<tr><td><code>find()</code></td><td>First matching element</td></tr>
<tr><td><code>some()</code></td><td>Any element matches?</td></tr>
<tr><td><code>every()</code></td><td>All elements match?</td></tr>
<tr><td><code>includes()</code></td><td>Contains value?</td></tr>
<tr><td><code>flat()</code></td><td>Flatten nested arrays</td></tr></table>""",
        'const products = [\n  { name: "Laptop", price: 999, category: "Electronics" },\n  { name: "Shirt", price: 29, category: "Clothing" },\n  { name: "Phone", price: 699, category: "Electronics" },\n  { name: "Book", price: 15, category: "Education" },\n  { name: "Headphones", price: 149, category: "Electronics" },\n];\n\n// map — transform\nconst names = products.map(p => p.name);\nconsole.log(names); // ["Laptop", "Shirt", "Phone", "Book", "Headphones"]\n\n// filter — select\nconst electronics = products.filter(p => p.category === "Electronics");\nconsole.log(electronics.length); // 3\n\n// reduce — accumulate\nconst total = products.reduce((sum, p) => sum + p.price, 0);\nconsole.log(`Total: $${total}`); // $1891\n\n// find & findIndex\nconst phone = products.find(p => p.name === "Phone");\nconsole.log(phone.price); // 699\n\n// Chaining\nconst expensiveNames = products\n  .filter(p => p.price > 100)\n  .map(p => p.name)\n  .sort();\nconsole.log(expensiveNames); // ["Headphones", "Laptop", "Phone"]\n\n// some & every\nconsole.log(products.some(p => p.price > 500));  // true\nconsole.log(products.every(p => p.price > 10));  // true',
        "Given an array of students with name and grade, find the average grade of students who scored above 60.",
        "Chain filter() and reduce(). Remember to divide by the filtered array length.", "",
        "fade-in", "intermediate", 20)
    add_quiz(db, l.id, "Array Methods Quiz", [
        ("Which method transforms each element?", "filter()", "map()", "reduce()", "find()", "b"),
        ("Which method reduces to a single value?", "map()", "filter()", "reduce()", "flat()", "c"),
        ("Does map() modify the original array?", "Yes", "No", "Sometimes", "Only with objects", "b"),
    ])

    l = add_lesson(db, m.id, 1, "Objects & Destructuring", "objects",
        """<h2>JavaScript Objects</h2>
<h3>Object Operations</h3>
<ul><li><code>Object.keys(obj)</code> — array of keys</li>
<li><code>Object.values(obj)</code> — array of values</li>
<li><code>Object.entries(obj)</code> — array of [key, value] pairs</li>
<li><code>Object.assign(target, source)</code> — merge objects</li>
<li><code>{...obj}</code> — spread (shallow copy)</li></ul>
<h3>Destructuring</h3>
<p>Extract values from objects/arrays into variables.</p>
<h3>JSON</h3>
<p><code>JSON.stringify()</code> converts objects to JSON strings.<br>
<code>JSON.parse()</code> converts JSON strings back to objects.</p>""",
        '// Object creation\nconst user = {\n  name: "Alice",\n  age: 25,\n  address: { city: "NYC", zip: "10001" },\n  greet() { return `Hi, I am ${this.name}`; }\n};\n\n// Destructuring\nconst { name, age, address: { city } } = user;\nconsole.log(name, age, city); // "Alice" 25 "NYC"\n\n// Rename & default\nconst { name: userName, role = "user" } = user;\n\n// Spread operator\nconst updated = { ...user, age: 26, role: "admin" };\n\n// Object methods\nconsole.log(Object.keys(user));    // ["name", "age", "address", "greet"]\nconsole.log(Object.values(user));  // ["Alice", 25, {city: "NYC"...}, fn]\n\n// Dynamic keys\nconst field = "email";\nconst data = { [field]: "alice@example.com" };\n\n// JSON\nconst json = JSON.stringify(user, null, 2);\nconsole.log(json);\nconst parsed = JSON.parse(json);\n\n// Optional chaining + nullish coalescing\nconst theme = user?.settings?.theme ?? "light";',
        "Create a function that merges two user objects, with the second object's values taking priority.",
        "Use the spread operator: { ...obj1, ...obj2 }. Later properties overwrite earlier ones.", "",
        "slide-up", "intermediate", 15)

    # ─── Module 5: DOM & Events ───────────────────
    m = add_module(db, c.id, "DOM Manipulation & Events", "dom-events",
                   "Interact with the page dynamically", 4, "🖱️")

    l = add_lesson(db, m.id, 0, "DOM Selection & Manipulation", "dom",
        """<h2>The Document Object Model (DOM)</h2>
<p>The DOM is a tree representation of your HTML that JavaScript can read and modify.</p>
<h3>Selecting Elements</h3>
<table class='info-table'><tr><th>Method</th><th>Returns</th><th>Use For</th></tr>
<tr><td><code>getElementById("id")</code></td><td>Single element</td><td>Unique elements</td></tr>
<tr><td><code>querySelector(".class")</code></td><td>First match</td><td>Any CSS selector</td></tr>
<tr><td><code>querySelectorAll("tag")</code></td><td>NodeList (all)</td><td>Multiple elements</td></tr>
<tr><td><code>getElementsByClassName</code></td><td>Live HTMLCollection</td><td>Live updates</td></tr></table>
<h3>Modifying Elements</h3>
<ul><li><code>el.textContent</code> — text only (safe from XSS)</li>
<li><code>el.innerHTML</code> — HTML content (XSS risk!)</li>
<li><code>el.style.property</code> — inline styles</li>
<li><code>el.classList.add/remove/toggle</code> — CSS classes</li>
<li><code>el.setAttribute/getAttribute</code> — attributes</li></ul>""",
        '// Select elements\nconst title = document.querySelector("h1");\nconst cards = document.querySelectorAll(".card");\n\n// Modify text and styles\ntitle.textContent = "Updated Title!";\ntitle.style.color = "#6C63FF";\ntitle.classList.add("animated", "fade-in");\n\n// Create elements\nconst card = document.createElement("div");\ncard.className = "card";\ncard.innerHTML = `\n  <h3>New Card</h3>\n  <p>Created with JavaScript!</p>\n`;\ndocument.querySelector(".container").appendChild(card);\n\n// Insert at specific position\ncontainer.insertBefore(card, container.firstChild);\n// Or use modern insertAdjacentHTML\ncontainer.insertAdjacentHTML("beforeend", "<p>Added!</p>");\n\n// Remove elements\ncard.remove();\n\n// Clone elements\nconst clone = card.cloneNode(true); // true = deep clone\n\n// Iterate NodeList\ncards.forEach(card => {\n  card.classList.add("visible");\n});',
        "Build a dynamic todo list: add items from an input, display them, and remove on click.",
        "Use createElement, appendChild, and addEventListener for the functionality.", "",
        "scale-in", "intermediate", 20)

    l = add_lesson(db, m.id, 1, "Event Handling & Delegation", "events",
        """<h2>JavaScript Events</h2>
<h3>Common Events</h3>
<table class='info-table'><tr><th>Event</th><th>Trigger</th><th>Common Use</th></tr>
<tr><td>click</td><td>Mouse click</td><td>Buttons, links</td></tr>
<tr><td>input</td><td>Value changes</td><td>Live search, validation</td></tr>
<tr><td>submit</td><td>Form submission</td><td>Form handling</td></tr>
<tr><td>keydown/keyup</td><td>Key press</td><td>Shortcuts, games</td></tr>
<tr><td>DOMContentLoaded</td><td>HTML parsed</td><td>Init scripts</td></tr>
<tr><td>scroll</td><td>Page scroll</td><td>Infinite scroll, animations</td></tr></table>
<h3>Event Delegation</h3>
<p>Instead of adding listeners to each child, add ONE to the parent. Events "bubble up" from child to parent.</p>
<div class='concept-box'><h3>💡 Why Event Delegation?</h3>
<p>1. Works for dynamically added elements<br>2. Less memory (fewer listeners)<br>3. Cleaner code</p></div>""",
        '// addEventListener\nconst btn = document.querySelector("#myBtn");\nbtn.addEventListener("click", (e) => {\n  console.log("Clicked!", e.target);\n});\n\n// Form handling\nconst form = document.querySelector("form");\nform.addEventListener("submit", (e) => {\n  e.preventDefault();\n  const data = new FormData(form);\n  console.log("Email:", data.get("email"));\n});\n\n// Event Delegation\nconst list = document.querySelector("#todo-list");\nlist.addEventListener("click", (e) => {\n  if (e.target.matches(".delete-btn")) {\n    e.target.closest("li").remove();\n  }\n  if (e.target.matches(".toggle-btn")) {\n    e.target.closest("li").classList.toggle("completed");\n  }\n});\n\n// Keyboard shortcuts\ndocument.addEventListener("keydown", (e) => {\n  if (e.ctrlKey && e.key === "s") {\n    e.preventDefault();\n    console.log("Saving...");\n  }\n});\n\n// Debounce (performance)\nfunction debounce(fn, delay = 300) {\n  let timer;\n  return (...args) => {\n    clearTimeout(timer);\n    timer = setTimeout(() => fn(...args), delay);\n  };\n}\n\nconst search = document.querySelector("#search");\nsearch.addEventListener("input", debounce((e) => {\n  console.log("Searching:", e.target.value);\n}));',
        "Create a list where clicking any item toggles its completion status, using event delegation.",
        "Add ONE listener to the parent <ul> and check e.target to determine which item was clicked.", "",
        "fade-in", "intermediate", 20)

    # ─── Module 6: Async JavaScript ───────────────────
    m = add_module(db, c.id, "Asynchronous JavaScript", "async",
                   "Promises, async/await, and the Fetch API", 5, "🌐")

    l = add_lesson(db, m.id, 0, "Promises & Async/Await", "promises",
        """<h2>Asynchronous JavaScript</h2>
<p>JavaScript is single-threaded but handles async operations with Promises and the event loop.</p>
<h3>Promise States</h3>
<ul><li><strong>Pending</strong> — initial state</li>
<li><strong>Fulfilled</strong> — completed successfully (.then)</li>
<li><strong>Rejected</strong> — failed (.catch)</li></ul>
<h3>async/await</h3>
<p>Syntactic sugar over Promises — makes async code look synchronous.</p>
<div class='concept-box'><h3>⚠️ Error Handling</h3>
<p>Always wrap <code>await</code> in <code>try/catch</code> blocks. Unhandled promise rejections cause silent failures.</p></div>""",
        '// Creating a Promise\nconst fetchData = (delay = 1000) => {\n  return new Promise((resolve, reject) => {\n    setTimeout(() => {\n      if (Math.random() > 0.1) {\n        resolve({ data: "Success!", timestamp: Date.now() });\n      } else {\n        reject(new Error("Random failure"));\n      }\n    }, delay);\n  });\n};\n\n// Promise chaining\nfetchData()\n  .then(result => {\n    console.log(result.data);\n    return fetchData(500);\n  })\n  .then(result => console.log("Second:", result.data))\n  .catch(err => console.error("Error:", err.message))\n  .finally(() => console.log("Done"));\n\n// Async/Await (cleaner!)\nasync function loadData() {\n  try {\n    const result1 = await fetchData();\n    console.log(result1.data);\n    const result2 = await fetchData(500);\n    console.log(result2.data);\n  } catch (error) {\n    console.error("Failed:", error.message);\n  }\n}\n\n// Parallel execution\nasync function loadAll() {\n  const [users, posts, comments] = await Promise.all([\n    fetch("/api/users").then(r => r.json()),\n    fetch("/api/posts").then(r => r.json()),\n    fetch("/api/comments").then(r => r.json()),\n  ]);\n  console.log(users, posts, comments);\n}',
        "Create an async function that fetches data from JSONPlaceholder API and displays user names.",
        "Use fetch() with await. The URL is https://jsonplaceholder.typicode.com/users", "",
        "slide-up", "advanced", 25)
    add_quiz(db, l.id, "Async JS Quiz", [
        ("What does async/await simplify?", "Loops", "Callbacks/Promises", "DOM manipulation", "CSS", "b"),
        ("Which runs promises in parallel?", "Promise.race()", "Promise.all()", "Promise.any()", "await all", "b"),
        ("How do you handle errors with async/await?", "if/else", "try/catch", ".catch()", "onError", "b"),
    ])

    l = add_lesson(db, m.id, 1, "Fetch API & HTTP Requests", "fetch-api",
        """<h2>Fetch API — HTTP Requests</h2>
<p>The Fetch API provides a modern way to make HTTP requests.</p>
<h3>HTTP Methods</h3>
<table class='info-table'><tr><th>Method</th><th>Purpose</th><th>Has Body?</th></tr>
<tr><td>GET</td><td>Retrieve data</td><td>No</td></tr>
<tr><td>POST</td><td>Create data</td><td>Yes</td></tr>
<tr><td>PUT</td><td>Replace data</td><td>Yes</td></tr>
<tr><td>PATCH</td><td>Partial update</td><td>Yes</td></tr>
<tr><td>DELETE</td><td>Remove data</td><td>Optional</td></tr></table>
<div class='concept-box'><h3>💡 Real-World Example</h3>
<p>When you tweet on Twitter, your browser sends a POST request with the tweet text. When you scroll, it sends GET requests to load more tweets.</p></div>""",
        'const API = "https://jsonplaceholder.typicode.com";\n\n// GET request\nasync function getUsers() {\n  const res = await fetch(`${API}/users`);\n  if (!res.ok) throw new Error(`HTTP ${res.status}`);\n  const users = await res.json();\n  return users;\n}\n\n// POST request\nasync function createPost(title, body) {\n  const res = await fetch(`${API}/posts`, {\n    method: "POST",\n    headers: { "Content-Type": "application/json" },\n    body: JSON.stringify({ title, body, userId: 1 }),\n  });\n  return await res.json();\n}\n\n// PUT request\nasync function updatePost(id, data) {\n  const res = await fetch(`${API}/posts/${id}`, {\n    method: "PUT",\n    headers: { "Content-Type": "application/json" },\n    body: JSON.stringify(data),\n  });\n  return await res.json();\n}\n\n// DELETE request\nasync function deletePost(id) {\n  await fetch(`${API}/posts/${id}`, { method: "DELETE" });\n}\n\n// Usage with error handling\ntry {\n  const users = await getUsers();\n  users.forEach(u => console.log(u.name));\n  const newPost = await createPost("Hello!", "My first post");\n  console.log("Created:", newPost);\n} catch (err) {\n  console.error("API Error:", err);\n}',
        "Build a function that fetches a user by ID and displays their details. Handle 404 errors.",
        "Check response.ok before parsing JSON. Throw error for non-200 responses.", "",
        "fade-in", "advanced", 20)

    # ─── Module 7: ES6+ & Modern JS ───────────────────
    m = add_module(db, c.id, "ES6+ Modern JavaScript", "es6-modern",
                   "Classes, modules, and modern JS features", 6, "🔮")

    l = add_lesson(db, m.id, 0, "Classes & Prototypes", "classes",
        """<h2>JavaScript Classes</h2>
<p>Classes are syntactic sugar over JavaScript's prototype-based inheritance.</p>
<h3>Class Features</h3>
<ul><li>Constructor method</li>
<li>Instance and static methods</li>
<li>Getters and setters</li>
<li>Inheritance with <code>extends</code></li>
<li>Private fields with <code>#</code></li></ul>""",
        'class Animal {\n  #sound; // private field\n\n  constructor(name, sound) {\n    this.name = name;\n    this.#sound = sound;\n  }\n\n  speak() {\n    return `${this.name} says ${this.#sound}!`;\n  }\n\n  get info() {\n    return `${this.name} (${this.constructor.name})`;\n  }\n\n  static create(name, sound) {\n    return new Animal(name, sound);\n  }\n}\n\nclass Dog extends Animal {\n  constructor(name, breed) {\n    super(name, "Woof");\n    this.breed = breed;\n  }\n\n  fetch(item) {\n    return `${this.name} fetches the ${item}!`;\n  }\n}\n\nconst dog = new Dog("Buddy", "Golden Retriever");\nconsole.log(dog.speak());      // "Buddy says Woof!"\nconsole.log(dog.fetch("ball")); // "Buddy fetches the ball!"\nconsole.log(dog.info);          // "Buddy (Dog)"\nconsole.log(dog instanceof Animal); // true',
        "Create a Vehicle base class and Car/Motorcycle subclasses with specific properties.",
        "Use extends for inheritance and super() to call the parent constructor.", "",
        "scale-in", "intermediate", 20)

    l = add_lesson(db, m.id, 1, "Modules & Modern Patterns", "modules",
        """<h2>ES6 Modules</h2>
<h3>Export/Import</h3>
<ul><li><code>export default</code> — one default per file</li>
<li><code>export { name }</code> — named exports (multiple per file)</li>
<li><code>import Name from './file'</code> — import default</li>
<li><code>import { name } from './file'</code> — import named</li></ul>
<h3>Modern JS Patterns</h3>
<ul><li><strong>Optional chaining</strong>: <code>obj?.prop?.nested</code></li>
<li><strong>Nullish coalescing</strong>: <code>value ?? default</code></li>
<li><strong>Logical assignment</strong>: <code>x ??= default</code></li>
<li><strong>Array.at()</strong>: <code>arr.at(-1)</code> (last element)</li>
<li><strong>structuredClone()</strong>: deep copy</li></ul>""",
        '// utils.js\nexport const API_URL = "https://api.example.com";\n\nexport function formatDate(date) {\n  return new Intl.DateTimeFormat("en-US").format(date);\n}\n\nexport function formatCurrency(amount) {\n  return new Intl.NumberFormat("en-US", {\n    style: "currency",\n    currency: "USD"\n  }).format(amount);\n}\n\nexport default class ApiClient {\n  constructor(baseURL) {\n    this.baseURL = baseURL;\n  }\n\n  async get(path) {\n    const res = await fetch(`${this.baseURL}${path}`);\n    return res.json();\n  }\n}\n\n// app.js\nimport ApiClient, { API_URL, formatDate, formatCurrency } from "./utils.js";\n\n// Modern JS features\nconst arr = [1, 2, 3, 4, 5];\nconsole.log(arr.at(-1));  // 5 (last element)\nconsole.log(arr.at(-2));  // 4\n\n// Deep clone\nconst original = { a: 1, nested: { b: 2 } };\nconst clone = structuredClone(original);\nclone.nested.b = 99;\nconsole.log(original.nested.b); // 2 (not affected!)\n\n// Logical assignment\nlet config = {};\nconfig.theme ??= "dark";     // assign if nullish\nconfig.debug ||= true;       // assign if falsy',
        "Create a utility module with at least 3 exported functions and import them in another file.",
        "Use named exports for individual functions, default export for the main class.", "",
        "fade-in", "advanced", 20)

    return c
