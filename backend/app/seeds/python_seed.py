"""Python Course — Comprehensive seed data (GeeksforGeeks-style)."""
from ..models.course import Course
from .helpers import add_module, add_lesson, add_quiz


def seed_python(db):
    c = Course(title="Python — Programming Mastery", slug="python", icon="🐍", color="#306998",
               description="Master Python from basics to advanced OOP. Build real projects with clean, Pythonic code and powerful libraries.",
               difficulty="Beginner to Advanced", estimated_hours=35)
    db.add(c); db.flush()

    # ─── Module 1: Python Basics ───────────────────
    m = add_module(db, c.id, "Python Basics", "basics",
                   "Variables, data types, operators, and I/O", 0, "🟢")

    l = add_lesson(db, m.id, 0, "Variables & Data Types", "variables",
        """<h2>Python Variables & Data Types</h2>
<p>Python is <strong>dynamically typed</strong> — no need to declare types. The interpreter figures it out.</p>
<h3>Core Data Types</h3>
<table class='info-table'><tr><th>Type</th><th>Example</th><th>Mutable?</th></tr>
<tr><td>int</td><td><code>42</code></td><td>❌</td></tr>
<tr><td>float</td><td><code>3.14</code></td><td>❌</td></tr>
<tr><td>str</td><td><code>"Hello"</code></td><td>❌</td></tr>
<tr><td>bool</td><td><code>True</code>, <code>False</code></td><td>❌</td></tr>
<tr><td>list</td><td><code>[1, 2, 3]</code></td><td>✅</td></tr>
<tr><td>tuple</td><td><code>(1, 2, 3)</code></td><td>❌</td></tr>
<tr><td>dict</td><td><code>{"key": "val"}</code></td><td>✅</td></tr>
<tr><td>set</td><td><code>{1, 2, 3}</code></td><td>✅</td></tr>
<tr><td>NoneType</td><td><code>None</code></td><td>—</td></tr></table>
<div class='concept-box'><h3>💡 Python Philosophy</h3>
<p><code>import this</code> — The Zen of Python. Beautiful is better than ugly. Explicit is better than implicit. Simple is better than complex.</p></div>""",
        '# Variables (no type declaration needed)\nname = "Python"\nversion = 3.12\nis_awesome = True\n\n# Type checking\nprint(type(name))    # <class \'str\'>\nprint(type(version)) # <class \'float\'>\n\n# Multiple assignment\nx, y, z = 1, 2, 3\na = b = c = 0\n\n# Type conversion\nage_str = "25"\nage_int = int(age_str)  # 25\npi = float("3.14")      # 3.14\n\n# f-strings (Python 3.6+)\nprint(f"{name} {version} is awesome: {is_awesome}")\n\n# String methods\ngreeting = "  Hello, World!  "\nprint(greeting.strip())       # "Hello, World!"\nprint(greeting.lower())       # "  hello, world!  "\nprint(greeting.replace("World", "Python"))\nprint(greeting.split(","))    # [\'  Hello\', \' World!  \']\n\n# Multiline strings\nquery = """\nSELECT *\nFROM users\nWHERE age > 18\n"""\nprint(query)',
        "Create variables for a student record: name, age, GPA, courses (list), and contact (dict).",
        "Use appropriate types: str for text, int for age, float for GPA, list for courses, dict for contact.", "",
        "fade-in", "beginner", 10)
    add_quiz(db, l.id, "Python Basics Quiz", [
        ("Which type is mutable?", "str", "int", "list", "tuple", "c"),
        ("How do you check a variable's type?", "typeof(x)", "type(x)", "x.type()", "check(x)", "b"),
        ("What does 'dynamically typed' mean?", "Types are declared explicitly", "Types are inferred at runtime", "Variables can't change type", "Only numbers are typed", "b"),
    ])

    l = add_lesson(db, m.id, 1, "Operators & Input/Output", "operators",
        """<h2>Python Operators</h2>
<h3>Arithmetic</h3>
<table class='info-table'><tr><th>Operator</th><th>Name</th><th>Example</th></tr>
<tr><td><code>+</code></td><td>Addition</td><td><code>5 + 3 = 8</code></td></tr>
<tr><td><code>-</code></td><td>Subtraction</td><td><code>5 - 3 = 2</code></td></tr>
<tr><td><code>*</code></td><td>Multiplication</td><td><code>5 * 3 = 15</code></td></tr>
<tr><td><code>/</code></td><td>Division (float)</td><td><code>7 / 2 = 3.5</code></td></tr>
<tr><td><code>//</code></td><td>Floor division</td><td><code>7 // 2 = 3</code></td></tr>
<tr><td><code>%</code></td><td>Modulo</td><td><code>7 % 2 = 1</code></td></tr>
<tr><td><code>**</code></td><td>Power</td><td><code>2 ** 10 = 1024</code></td></tr></table>
<h3>Comparison & Logical</h3>
<p><code>==</code>, <code>!=</code>, <code>&gt;</code>, <code>&lt;</code>, <code>&gt;=</code>, <code>&lt;=</code></p>
<p><code>and</code>, <code>or</code>, <code>not</code> (Python uses words, not symbols!)</p>
<h3>Membership & Identity</h3>
<p><code>in</code> — check membership | <code>is</code> — check identity (same object)</p>""",
        "# Arithmetic\nprint(17 / 5)   # 3.4 (true division)\nprint(17 // 5)  # 3 (floor division)\nprint(17 % 5)   # 2 (remainder)\nprint(2 ** 10)  # 1024 (power)\n\n# Comparison\nprint(5 == 5.0)  # True (value equality)\nprint(5 is 5.0)  # False (different objects)\n\n# Logical operators\nx = 15\nprint(10 < x < 20)  # True (chained comparison!)\nprint(x > 10 and x < 20)  # True\n\n# Membership\nfruits = ['apple', 'banana', 'cherry']\nprint('banana' in fruits)  # True\nprint('grape' not in fruits)  # True\n\n# Input/Output\nname = input('Enter your name: ')\nage = int(input('Enter your age: '))\nprint(f'Hello {name}! In 10 years you will be {age + 10}.')\n\n# Formatted output\nprice = 49.99\nprint(f'Price: ${price:.2f}')    # $49.99\nprint(format('Python', '>20'))    # Right-aligned\nprint(f'{95:>20}')                # Right-aligned number",
        "Write a program that takes two numbers as input and displays all arithmetic operations on them.",
        "Use int() or float() to convert input strings to numbers.", "",
        "slide-up", "beginner", 10)

    # ─── Module 2: Control Flow ───────────────────
    m = add_module(db, c.id, "Control Flow", "control-flow",
                   "if/elif/else, loops, and comprehensions", 1, "🔀")

    l = add_lesson(db, m.id, 0, "Conditionals & Match", "conditionals",
        """<h2>Python Conditionals</h2>
<h3>if / elif / else</h3>
<p>Python uses <strong>indentation</strong> (not braces!) to define code blocks.</p>
<h3>match/case (Python 3.10+)</h3>
<p>Python's version of switch/case — called <strong>structural pattern matching</strong>.</p>
<h3>Ternary Expression</h3>
<p><code>value_if_true if condition else value_if_false</code></p>
<div class='concept-box'><h3>💡 Truthy & Falsy in Python</h3>
<p>Falsy: <code>False</code>, <code>0</code>, <code>""</code>, <code>[]</code>, <code>{}</code>, <code>None</code><br>
Everything else is truthy, including <code>"0"</code> and <code>[0]</code>!</p></div>""",
        '# if/elif/else\nscore = 85\n\nif score >= 90:\n    grade = "A"\nelif score >= 80:\n    grade = "B"\nelif score >= 70:\n    grade = "C"\nelse:\n    grade = "F"\n\nprint(f"Score: {score}, Grade: {grade}")\n\n# Ternary expression\nstatus = "Pass" if score >= 60 else "Fail"\nprint(status)\n\n# match/case (Python 3.10+)\ndef http_status(code):\n    match code:\n        case 200:\n            return "OK"\n        case 404:\n            return "Not Found"\n        case 500:\n            return "Server Error"\n        case _:\n            return f"Unknown ({code})"\n\nprint(http_status(404))  # "Not Found"\n\n# Guard clauses (Pythonic pattern)\ndef process_user(user):\n    if not user:\n        return "No user provided"\n    if not user.get("email"):\n        return "Email required"\n    # Main logic here\n    return f"Processing {user[\'email\']}"',
        "Write a function that classifies BMI: underweight (<18.5), normal, overweight, obese (>30).",
        "Use if/elif/else with float comparisons.", "",
        "fade-in", "beginner", 10)

    l = add_lesson(db, m.id, 1, "Loops & Comprehensions", "loops",
        """<h2>Python Loops</h2>
<h3>for Loop</h3>
<p>Python's <code>for</code> iterates over any iterable (list, string, range, dict, etc.).</p>
<h3>Useful Loop Functions</h3>
<table class='info-table'><tr><th>Function</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>range()</code></td><td>Number sequence</td><td><code>range(0, 10, 2)</code></td></tr>
<tr><td><code>enumerate()</code></td><td>Index + value</td><td><code>for i, v in enumerate(lst)</code></td></tr>
<tr><td><code>zip()</code></td><td>Pair iterables</td><td><code>for a, b in zip(x, y)</code></td></tr>
<tr><td><code>reversed()</code></td><td>Reverse iterate</td><td><code>for x in reversed(lst)</code></td></tr></table>
<h3>List Comprehensions</h3>
<p>One-line list creation: <code>[expression for item in iterable if condition]</code></p>
<div class='concept-box'><h3>💡 Comprehension Types</h3>
<p>List: <code>[x**2 for x in range(10)]</code><br>
Dict: <code>{k: v for k, v in pairs}</code><br>
Set: <code>{x % 3 for x in range(10)}</code><br>
Generator: <code>(x**2 for x in range(10))</code></p></div>""",
        '# for loop with range\nfor i in range(5):\n    print(f"Count: {i}")  # 0 to 4\n\n# enumerate\nfruits = ["apple", "banana", "cherry"]\nfor idx, fruit in enumerate(fruits, start=1):\n    print(f"{idx}. {fruit}")\n\n# zip\nnames = ["Alice", "Bob", "Charlie"]\nscores = [95, 87, 92]\nfor name, score in zip(names, scores):\n    print(f"{name}: {score}")\n\n# List comprehension\nsquares = [x**2 for x in range(10)]\nprint(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]\n\nevens = [x for x in range(20) if x % 2 == 0]\nprint(evens)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]\n\n# Dict comprehension\nword = "mississippi"\nchar_count = {c: word.count(c) for c in set(word)}\nprint(char_count)  # {\'m\': 1, \'i\': 4, \'s\': 4, \'p\': 2}\n\n# Nested comprehension (matrix)\nmatrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]\nprint(matrix)  # [[1,2,3], [2,4,6], [3,6,9]]\n\n# while loop\nimport random\nattempts = 0\ntarget = random.randint(1, 10)\nwhile True:\n    guess = random.randint(1, 10)\n    attempts += 1\n    if guess == target:\n        print(f"Found {target} in {attempts} attempts!")\n        break',
        "Create a list comprehension that generates all prime numbers up to 100.",
        "A number n is prime if it's not divisible by any number from 2 to √n.", "",
        "slide-up", "beginner", 15)
    add_quiz(db, l.id, "Python Loops Quiz", [
        ("What does enumerate() return?", "Only indices", "Only values", "Index-value pairs", "A dictionary", "c"),
        ("Which creates a list from a comprehension?", "() parentheses", "[] brackets", "{} braces", "<> angles", "b"),
        ("What does zip() do?", "Compresses files", "Pairs elements from iterables", "Sorts lists", "Merges dicts", "b"),
    ])

    # ─── Module 3: Functions ───────────────────
    m = add_module(db, c.id, "Functions & Decorators", "functions",
                   "Functions, *args/**kwargs, decorators, and generators", 2, "⚙️")

    l = add_lesson(db, m.id, 0, "Functions & Parameters", "function-basics",
        """<h2>Python Functions</h2>
<h3>Parameter Types</h3>
<table class='info-table'><tr><th>Type</th><th>Syntax</th><th>Example</th></tr>
<tr><td>Positional</td><td><code>def f(a, b)</code></td><td><code>f(1, 2)</code></td></tr>
<tr><td>Default</td><td><code>def f(a=1)</code></td><td><code>f()</code> or <code>f(5)</code></td></tr>
<tr><td>*args</td><td><code>def f(*args)</code></td><td>Variable positional</td></tr>
<tr><td>**kwargs</td><td><code>def f(**kwargs)</code></td><td>Variable keyword</td></tr>
<tr><td>Keyword-only</td><td><code>def f(*, key)</code></td><td>Must use name</td></tr>
<tr><td>Positional-only</td><td><code>def f(a, /)</code></td><td>Can't use name</td></tr></table>
<h3>Lambda Functions</h3>
<p>Anonymous single-expression functions: <code>lambda x: x ** 2</code></p>
<div class='concept-box'><h3>⚠️ Mutable Default Arguments</h3>
<p>NEVER use mutable defaults like <code>def f(lst=[])</code>. The list is shared across calls! Use <code>def f(lst=None)</code> instead.</p></div>""",
        'def greet(name, greeting="Hello"):\n    """Greet a person with a custom greeting."""\n    return f"{greeting}, {name}!"\n\nprint(greet("Alice"))          # "Hello, Alice!"\nprint(greet("Bob", "Hi"))      # "Hi, Bob!"\n\n# *args and **kwargs\ndef flexible(*args, **kwargs):\n    print(f"Args: {args}")\n    print(f"Kwargs: {kwargs}")\n\nflexible(1, 2, 3, name="Alice", age=25)\n# Args: (1, 2, 3)\n# Kwargs: {\'name\': \'Alice\', \'age\': 25}\n\n# Type hints (Python 3.5+)\ndef calculate_area(radius: float) -> float:\n    """Calculate circle area."""\n    import math\n    return math.pi * radius ** 2\n\n# Lambda functions\nsquare = lambda x: x ** 2\nstudents = [("Alice", 95), ("Bob", 87), ("Charlie", 92)]\nstudents.sort(key=lambda s: s[1], reverse=True)\nprint(students)  # sorted by score descending\n\n# Higher-order functions\nnumbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]\nevens = list(filter(lambda x: x % 2 == 0, numbers))\nsquared = list(map(lambda x: x ** 2, numbers))\nprint(evens)    # [2, 4, 6, 8, 10]\nprint(squared)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]',
        "Write a function that accepts any number of arguments and returns their average.",
        "Use *args to accept variable arguments. Sum them and divide by len(args).", "",
        "fade-in", "beginner", 15)

    l = add_lesson(db, m.id, 1, "Decorators & Generators", "decorators",
        """<h2>Decorators & Generators</h2>
<h3>Decorators</h3>
<p>A decorator is a function that wraps another function to add behavior — like middleware for functions.</p>
<h3>Generators</h3>
<p>Functions that <code>yield</code> values one at a time, saving memory for large datasets.</p>
<div class='concept-box'><h3>💡 Real-World Decorators</h3>
<ul><li><code>@login_required</code> — authentication check</li>
<li><code>@cache</code> — memoization</li>
<li><code>@property</code> — getter/setter</li>
<li><code>@staticmethod</code> — no self parameter</li>
<li><code>@app.route()</code> — Flask/FastAPI routing</li></ul></div>""",
        'import time\nimport functools\n\n# Decorator: timing function\ndef timer(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        start = time.perf_counter()\n        result = func(*args, **kwargs)\n        elapsed = time.perf_counter() - start\n        print(f"{func.__name__} took {elapsed:.4f}s")\n        return result\n    return wrapper\n\n@timer\ndef slow_function():\n    time.sleep(0.1)\n    return "Done!"\n\nresult = slow_function()  # "slow_function took 0.100Xs"\n\n# Decorator with arguments\ndef repeat(n):\n    def decorator(func):\n        @functools.wraps(func)\n        def wrapper(*args, **kwargs):\n            for _ in range(n):\n                result = func(*args, **kwargs)\n            return result\n        return wrapper\n    return decorator\n\n@repeat(3)\ndef say_hello():\n    print("Hello!")\n\nsay_hello()  # prints "Hello!" three times\n\n# Generator\ndef fibonacci(limit):\n    a, b = 0, 1\n    while a < limit:\n        yield a\n        a, b = b, a + b\n\nfor num in fibonacci(100):\n    print(num, end=" ")  # 0 1 1 2 3 5 8 13 21 34 55 89\n\n# Generator expression (like list comp but lazy)\nsum_of_squares = sum(x**2 for x in range(1000000))  # memory efficient!',
        "Write a decorator that logs function calls with their arguments and return values.",
        "Use *args and **kwargs in the wrapper. Print function name, args, and result.", "",
        "scale-in", "advanced", 25)

    # ─── Module 4: Data Structures ───────────────────
    m = add_module(db, c.id, "Collections & Data Structures", "data-structures",
                   "Lists, dicts, sets, and the collections module", 3, "📚")

    l = add_lesson(db, m.id, 0, "Lists, Tuples & Sets", "sequences",
        """<h2>Python Collections</h2>
<h3>List vs Tuple vs Set</h3>
<table class='info-table'><tr><th>Feature</th><th>List</th><th>Tuple</th><th>Set</th></tr>
<tr><td>Syntax</td><td><code>[1, 2, 3]</code></td><td><code>(1, 2, 3)</code></td><td><code>{1, 2, 3}</code></td></tr>
<tr><td>Mutable?</td><td>✅</td><td>❌</td><td>✅</td></tr>
<tr><td>Ordered?</td><td>✅</td><td>✅</td><td>❌</td></tr>
<tr><td>Duplicates?</td><td>✅</td><td>✅</td><td>❌</td></tr>
<tr><td>Use Case</td><td>General sequences</td><td>Fixed records</td><td>Unique items</td></tr></table>
<h3>List Methods</h3>
<p><code>append</code>, <code>extend</code>, <code>insert</code>, <code>remove</code>, <code>pop</code>, <code>sort</code>, <code>reverse</code>, <code>index</code>, <code>count</code></p>
<h3>Set Operations</h3>
<p>Union <code>|</code>, Intersection <code>&</code>, Difference <code>-</code>, Symmetric difference <code>^</code></p>""",
        '# Lists\nnumbers = [3, 1, 4, 1, 5, 9, 2, 6]\nnumbers.sort()            # [1, 1, 2, 3, 4, 5, 6, 9]\nnumbers.append(7)         # adds 7 to end\nnumbers.insert(0, 0)      # insert 0 at index 0\npopped = numbers.pop()    # removes and returns last\n\n# Slicing\nprint(numbers[2:5])    # [2, 3, 4]\nprint(numbers[::2])    # every 2nd element\nprint(numbers[::-1])   # reversed copy\n\n# Tuples (immutable)\ncoordinates = (40.7128, -74.0060)\nlat, lng = coordinates  # unpacking\nprint(f"NYC: {lat}°N, {lng}°W")\n\n# Named tuple\nfrom collections import namedtuple\nPoint = namedtuple("Point", ["x", "y"])\np = Point(3, 4)\nprint(f"Distance: {(p.x**2 + p.y**2)**0.5:.2f}")\n\n# Sets\nA = {1, 2, 3, 4, 5}\nB = {4, 5, 6, 7, 8}\nprint(A | B)   # Union: {1, 2, 3, 4, 5, 6, 7, 8}\nprint(A & B)   # Intersection: {4, 5}\nprint(A - B)   # Difference: {1, 2, 3}\nprint(A ^ B)   # Symmetric diff: {1, 2, 3, 6, 7, 8}\n\n# Remove duplicates\nduplicates = [1, 2, 2, 3, 3, 3, 4]\nunique = list(set(duplicates))  # [1, 2, 3, 4]',
        "Write a function that finds the intersection of two lists without using sets.",
        "Iterate through one list and check membership in the other. Avoid duplicates.", "",
        "fade-in", "intermediate", 15)

    l = add_lesson(db, m.id, 1, "Dictionaries & Collections Module", "dictionaries",
        """<h2>Python Dictionaries</h2>
<h3>Dict Methods</h3>
<table class='info-table'><tr><th>Method</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>get(key, default)</code></td><td>Safe access</td><td><code>d.get("x", 0)</code></td></tr>
<tr><td><code>setdefault(key, val)</code></td><td>Get or set</td><td>Auto-initialize</td></tr>
<tr><td><code>update(other)</code></td><td>Merge dicts</td><td><code>d.update(d2)</code></td></tr>
<tr><td><code>keys/values/items</code></td><td>Views</td><td>Iteration</td></tr>
<tr><td><code>pop(key)</code></td><td>Remove & return</td><td><code>d.pop("x")</code></td></tr></table>
<h3>collections Module</h3>
<p><code>Counter</code>, <code>defaultdict</code>, <code>OrderedDict</code>, <code>deque</code></p>""",
        '# Dictionary\nuser = {"name": "Alice", "age": 25, "city": "NYC"}\n\n# Safe access\nprint(user.get("email", "N/A"))  # "N/A"\n\n# Merge dicts (Python 3.9+)\ndefaults = {"theme": "dark", "lang": "en"}\nprefs = {"lang": "fr"}\nconfig = defaults | prefs  # {"theme": "dark", "lang": "fr"}\n\n# Dict comprehension\nword = "hello world"\nfreq = {c: word.count(c) for c in set(word) if c != " "}\nprint(freq)  # {\'h\': 1, \'e\': 1, \'l\': 3, ...}\n\n# collections.Counter\nfrom collections import Counter\nwords = "the cat sat on the mat the cat".split()\ncount = Counter(words)\nprint(count.most_common(3))  # [(\'the\', 3), (\'cat\', 2), ...]\n\n# collections.defaultdict\nfrom collections import defaultdict\ngrouped = defaultdict(list)\nstudents = [("Math", "Alice"), ("Science", "Bob"), ("Math", "Charlie")]\nfor subject, student in students:\n    grouped[subject].append(student)\nprint(dict(grouped))  # {"Math": ["Alice", "Charlie"], ...}\n\n# collections.deque (double-ended queue)\nfrom collections import deque\ndq = deque([1, 2, 3])\ndq.appendleft(0)  # [0, 1, 2, 3]\ndq.rotate(1)       # [3, 0, 1, 2]',
        "Write a function that counts word frequency in a text and returns the top 5 words.",
        "Use collections.Counter and its most_common() method.", "",
        "slide-up", "intermediate", 20)
    add_quiz(db, l.id, "Python Collections Quiz", [
        ("Which collection prevents duplicates?", "list", "tuple", "set", "dict", "c"),
        ("What does dict.get(key, default) do?", "Always returns default", "Returns value or default if missing", "Raises error if missing", "Creates the key", "b"),
        ("What does Counter.most_common(3) return?", "3 random elements", "Bottom 3", "Top 3 by count", "First 3", "c"),
    ])

    # ─── Module 5: OOP ───────────────────
    m = add_module(db, c.id, "Object-Oriented Programming", "oop",
                   "Classes, inheritance, polymorphism, and magic methods", 4, "🏗️")

    l = add_lesson(db, m.id, 0, "Classes & Objects", "classes",
        """<h2>Python Classes</h2>
<h3>Class Components</h3>
<ul><li><code>__init__</code> — constructor</li>
<li><code>self</code> — reference to the instance</li>
<li>Instance variables — unique per object</li>
<li>Class variables — shared across instances</li>
<li>Methods — functions bound to a class</li></ul>
<h3>Access Modifiers (Convention)</h3>
<ul><li><code>public</code> — no prefix (accessible everywhere)</li>
<li><code>_protected</code> — single underscore (convention only)</li>
<li><code>__private</code> — double underscore (name mangling)</li></ul>""",
        'class BankAccount:\n    """A simple bank account class."""\n    bank_name = "PyBank"  # Class variable\n    _total_accounts = 0\n\n    def __init__(self, owner: str, balance: float = 0):\n        self.owner = owner\n        self._balance = balance  # protected\n        self.__pin = "1234"     # private (name mangled)\n        BankAccount._total_accounts += 1\n\n    @property\n    def balance(self):\n        return self._balance\n\n    def deposit(self, amount: float) -> None:\n        if amount <= 0:\n            raise ValueError("Deposit must be positive")\n        self._balance += amount\n        print(f"Deposited ${amount:.2f}. Balance: ${self._balance:.2f}")\n\n    def withdraw(self, amount: float) -> None:\n        if amount > self._balance:\n            raise ValueError("Insufficient funds")\n        self._balance -= amount\n        print(f"Withdrew ${amount:.2f}. Balance: ${self._balance:.2f}")\n\n    @classmethod\n    def get_total_accounts(cls):\n        return cls._total_accounts\n\n    @staticmethod\n    def validate_amount(amount):\n        return isinstance(amount, (int, float)) and amount > 0\n\n    def __str__(self):\n        return f"Account({self.owner}, ${self._balance:.2f})"\n\n    def __repr__(self):\n        return f"BankAccount(\'{self.owner}\', {self._balance})"\n\n# Usage\nacc = BankAccount("Alice", 1000)\nacc.deposit(500)\nacc.withdraw(200)\nprint(acc)  # Account(Alice, $1300.00)',
        "Create a Student class with name, grades list, and methods to add grades and calculate GPA.",
        "Use @property for GPA (computed). Add validation in the add_grade method.", "",
        "scale-in", "intermediate", 20)

    l = add_lesson(db, m.id, 1, "Inheritance & Polymorphism", "inheritance",
        """<h2>Inheritance & Polymorphism</h2>
<h3>Types of Inheritance</h3>
<ul><li><strong>Single</strong>: class Child(Parent)</li>
<li><strong>Multiple</strong>: class Child(Parent1, Parent2)</li>
<li><strong>Multi-level</strong>: class Grandchild(Child(Parent))</li></ul>
<h3>Key Concepts</h3>
<ul><li><code>super()</code> — call parent methods</li>
<li><code>isinstance()</code> — check type</li>
<li><code>issubclass()</code> — check inheritance</li>
<li>Method Resolution Order (MRO)</li></ul>
<h3>Abstract Base Classes</h3>
<p>Use <code>ABC</code> and <code>@abstractmethod</code> to define interfaces that subclasses must implement.</p>""",
        'from abc import ABC, abstractmethod\n\nclass Shape(ABC):\n    """Abstract base class for shapes."""\n\n    @abstractmethod\n    def area(self) -> float:\n        pass\n\n    @abstractmethod\n    def perimeter(self) -> float:\n        pass\n\n    def __str__(self):\n        return f"{self.__class__.__name__}(area={self.area():.2f})"\n\n\nclass Circle(Shape):\n    def __init__(self, radius: float):\n        self.radius = radius\n\n    def area(self) -> float:\n        import math\n        return math.pi * self.radius ** 2\n\n    def perimeter(self) -> float:\n        import math\n        return 2 * math.pi * self.radius\n\n\nclass Rectangle(Shape):\n    def __init__(self, width: float, height: float):\n        self.width = width\n        self.height = height\n\n    def area(self) -> float:\n        return self.width * self.height\n\n    def perimeter(self) -> float:\n        return 2 * (self.width + self.height)\n\n\n# Polymorphism\nshapes = [Circle(5), Rectangle(4, 6), Circle(3)]\nfor shape in shapes:\n    print(f"{shape} — Perimeter: {shape.perimeter():.2f}")\n\n# Total area\ntotal = sum(s.area() for s in shapes)\nprint(f"Total area: {total:.2f}")',
        "Create an Animal hierarchy: Animal (base) → Dog, Cat with speak() and a Zoo class that stores animals.",
        "Make Animal abstract with abstractmethod for speak. Zoo should have add_animal and make_noise methods.", "",
        "fade-in", "advanced", 20)

    # ─── Module 6: File Handling & Exceptions ───────────────────
    m = add_module(db, c.id, "File I/O & Error Handling", "files-errors",
                   "File operations, exceptions, and context managers", 5, "📁")

    l = add_lesson(db, m.id, 0, "File Operations", "file-io",
        """<h2>Python File I/O</h2>
<h3>File Modes</h3>
<table class='info-table'><tr><th>Mode</th><th>Purpose</th><th>Creates?</th><th>Truncates?</th></tr>
<tr><td><code>'r'</code></td><td>Read</td><td>❌</td><td>❌</td></tr>
<tr><td><code>'w'</code></td><td>Write</td><td>✅</td><td>✅</td></tr>
<tr><td><code>'a'</code></td><td>Append</td><td>✅</td><td>❌</td></tr>
<tr><td><code>'r+'</code></td><td>Read & Write</td><td>❌</td><td>❌</td></tr>
<tr><td><code>'rb'</code></td><td>Binary read</td><td>❌</td><td>❌</td></tr></table>
<h3>The <code>with</code> Statement</h3>
<p>Context manager that automatically closes files — always use <code>with</code>!</p>""",
        '# Writing to a file\nwith open("output.txt", "w") as f:\n    f.write("Hello, World!\\n")\n    f.write("Python file I/O is easy.\\n")\n\n# Reading a file\nwith open("output.txt", "r") as f:\n    content = f.read()  # entire file as string\nprint(content)\n\n# Read line by line (memory efficient)\nwith open("output.txt") as f:\n    for line in f:\n        print(line.strip())\n\n# Read all lines into a list\nwith open("output.txt") as f:\n    lines = f.readlines()\nprint(lines)\n\n# Append to file\nwith open("log.txt", "a") as f:\n    from datetime import datetime\n    f.write(f"[{datetime.now()}] Event logged\\n")\n\n# Working with CSV\nimport csv\n\n# Write CSV\nwith open("students.csv", "w", newline="") as f:\n    writer = csv.DictWriter(f, fieldnames=["name", "grade"])\n    writer.writeheader()\n    writer.writerow({"name": "Alice", "grade": 95})\n    writer.writerow({"name": "Bob", "grade": 87})\n\n# Read CSV\nwith open("students.csv") as f:\n    reader = csv.DictReader(f)\n    for row in reader:\n        print(f"{row[\"name\"]}: {row[\"grade\"]}")\n\n# JSON\nimport json\ndata = {"users": [{"name": "Alice"}, {"name": "Bob"}]}\nwith open("data.json", "w") as f:\n    json.dump(data, f, indent=2)',
        "Write a program that reads a text file, counts word frequency, and writes results to a new file.",
        "Use collections.Counter for counting. Write format: 'word: count' per line, sorted by frequency.", "",
        "slide-up", "intermediate", 15)

    l = add_lesson(db, m.id, 1, "Exception Handling", "exceptions",
        """<h2>Python Exception Handling</h2>
<h3>Common Exceptions</h3>
<table class='info-table'><tr><th>Exception</th><th>Cause</th></tr>
<tr><td><code>ValueError</code></td><td>Wrong value type</td></tr>
<tr><td><code>TypeError</code></td><td>Wrong operation for type</td></tr>
<tr><td><code>KeyError</code></td><td>Dict key not found</td></tr>
<tr><td><code>IndexError</code></td><td>List index out of range</td></tr>
<tr><td><code>FileNotFoundError</code></td><td>File doesn't exist</td></tr>
<tr><td><code>ZeroDivisionError</code></td><td>Division by zero</td></tr>
<tr><td><code>AttributeError</code></td><td>Attribute doesn't exist</td></tr></table>
<h3>Custom Exceptions</h3>
<p>Create your own exceptions by inheriting from <code>Exception</code>.</p>""",
        '# try/except/else/finally\ntry:\n    number = int(input("Enter a number: "))\n    result = 100 / number\nexcept ValueError:\n    print("Not a valid number!")\nexcept ZeroDivisionError:\n    print("Cannot divide by zero!")\nexcept Exception as e:\n    print(f"Unexpected error: {e}")\nelse:\n    print(f"Result: {result}")  # runs if no exception\nfinally:\n    print("Cleanup done")  # always runs\n\n# Custom exception\nclass InsufficientFundsError(Exception):\n    def __init__(self, balance, amount):\n        self.balance = balance\n        self.amount = amount\n        super().__init__(\n            f"Cannot withdraw ${amount:.2f}. "\n            f"Balance: ${balance:.2f}"\n        )\n\ndef withdraw(balance, amount):\n    if amount > balance:\n        raise InsufficientFundsError(balance, amount)\n    return balance - amount\n\ntry:\n    new_balance = withdraw(100, 150)\nexcept InsufficientFundsError as e:\n    print(e)  # "Cannot withdraw $150.00. Balance: $100.00"\n\n# Context manager (custom)\nclass Timer:\n    def __enter__(self):\n        import time\n        self.start = time.perf_counter()\n        return self\n\n    def __exit__(self, *args):\n        import time\n        self.elapsed = time.perf_counter() - self.start\n        print(f"Elapsed: {self.elapsed:.4f}s")\n\nwith Timer():\n    sum(range(1000000))',
        "Create a custom exception for password validation (too short, no uppercase, no digit).",
        "Inherit from Exception. Add a 'violations' list attribute with specific failure reasons.", "",
        "fade-in", "intermediate", 20)
    add_quiz(db, l.id, "Exception Handling Quiz", [
        ("Which block runs if NO exception occurs?", "except", "else", "finally", "try", "b"),
        ("Which block ALWAYS runs?", "except", "else", "finally", "try", "c"),
        ("How do you create a custom exception?", "class E(Error)", "class E(Exception)", "raise CustomError", "except E as new", "b"),
    ])

    # ─── Module 7: Modules & Packages ───────────────────
    m = add_module(db, c.id, "Modules & Standard Library", "modules",
                   "Import system, pip, and essential standard library modules", 6, "📦")

    l = add_lesson(db, m.id, 0, "Modules & Pip", "module-system",
        """<h2>Python Modules & Packages</h2>
<h3>Import Methods</h3>
<ul><li><code>import module</code> — import entire module</li>
<li><code>from module import func</code> — import specific items</li>
<li><code>from module import *</code> — import all (avoid!)</li>
<li><code>import module as alias</code> — import with alias</li></ul>
<h3>Essential Standard Library</h3>
<table class='info-table'><tr><th>Module</th><th>Purpose</th></tr>
<tr><td><code>os / pathlib</code></td><td>File system operations</td></tr>
<tr><td><code>datetime</code></td><td>Date/time handling</td></tr>
<tr><td><code>json</code></td><td>JSON encoding/decoding</td></tr>
<tr><td><code>re</code></td><td>Regular expressions</td></tr>
<tr><td><code>math</code></td><td>Mathematical functions</td></tr>
<tr><td><code>random</code></td><td>Random number generation</td></tr>
<tr><td><code>itertools</code></td><td>Iteration utilities</td></tr>
<tr><td><code>functools</code></td><td>Higher-order functions</td></tr></table>""",
        '# Standard library examples\n\n# datetime\nfrom datetime import datetime, timedelta\nnow = datetime.now()\nprint(f"Now: {now.strftime(\'%Y-%m-%d %H:%M\')}")\ntomorrow = now + timedelta(days=1)\n\n# pathlib (modern file paths)\nfrom pathlib import Path\nhome = Path.home()\ndata_dir = home / "Documents" / "data"\ndata_dir.mkdir(parents=True, exist_ok=True)\n\nfor py_file in Path(".").glob("**/*.py"):\n    print(py_file)\n\n# re (regular expressions)\nimport re\ntext = "Contact: alice@email.com or bob@company.org"\nemails = re.findall(r"[\\w.+-]+@[\\w-]+\\.[\\w.]+", text)\nprint(emails)  # [\'alice@email.com\', \'bob@company.org\']\n\n# random\nimport random\nprint(random.randint(1, 100))     # random int 1-100\nprint(random.choice(["a", "b"]))  # random element\nprint(random.sample(range(50), 6)) # 6 unique numbers\n\ncolors = ["red", "blue", "green"]\nrandom.shuffle(colors)  # shuffle in place\n\n# itertools\nfrom itertools import chain, combinations, product\n\n# chain: flatten multiple iterables\nprint(list(chain([1, 2], [3, 4], [5])))  # [1, 2, 3, 4, 5]\n\n# combinations\nprint(list(combinations("ABCD", 2)))  # all 2-letter combos\n\n# functools\nfrom functools import lru_cache\n\n@lru_cache(maxsize=128)\ndef fib(n):\n    if n < 2:\n        return n\n    return fib(n-1) + fib(n-2)\n\nprint(fib(100))  # instant with caching',
        "Create a Python script that renames all files in a directory by adding a date prefix.",
        "Use pathlib.Path for file operations and datetime for the date prefix.", "",
        "fade-in", "advanced", 20)

    return c
