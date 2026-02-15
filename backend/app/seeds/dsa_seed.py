"""DSA Course — Comprehensive seed data (GeeksforGeeks-style)."""
from ..models.course import Course
from .helpers import add_module, add_lesson, add_quiz


def seed_dsa(db):
    c = Course(title="DSA — Data Structures & Algorithms", slug="dsa", icon="🧮", color="#e74c3c",
               description="Master the fundamentals of Data Structures and Algorithms with visual explanations, pseudocode, and Python implementations.",
               difficulty="Intermediate to Advanced", estimated_hours=45)
    db.add(c); db.flush()

    # ─── Module 1: Complexity Analysis ───────────────────
    m = add_module(db, c.id, "Complexity Analysis", "complexity",
                   "Big O notation, time and space complexity", 0, "📈")

    l = add_lesson(db, m.id, 0, "Big O Notation", "big-o",
        """<h2>Big O Notation — Algorithm Efficiency</h2>
<p>Big O measures how an algorithm's time/space grows as input size increases.</p>
<h3>Complexity Classes (Fast → Slow)</h3>
<table class='info-table'><tr><th>Big O</th><th>Name</th><th>Example</th><th>1000 items</th></tr>
<tr><td><code>O(1)</code></td><td>Constant</td><td>Array access by index</td><td>1</td></tr>
<tr><td><code>O(log n)</code></td><td>Logarithmic</td><td>Binary search</td><td>~10</td></tr>
<tr><td><code>O(n)</code></td><td>Linear</td><td>Linear search</td><td>1,000</td></tr>
<tr><td><code>O(n log n)</code></td><td>Linearithmic</td><td>Merge sort</td><td>~10,000</td></tr>
<tr><td><code>O(n²)</code></td><td>Quadratic</td><td>Bubble sort</td><td>1,000,000</td></tr>
<tr><td><code>O(2ⁿ)</code></td><td>Exponential</td><td>Recursive Fibonacci</td><td>Impossible</td></tr>
<tr><td><code>O(n!)</code></td><td>Factorial</td><td>Permutations</td><td>Impossible</td></tr></table>
<h3>Rules</h3>
<ol><li>Drop constants: O(2n) → O(n)</li>
<li>Drop lower terms: O(n² + n) → O(n²)</li>
<li>Worst case matters most</li>
<li>Different inputs = different variables</li></ol>
<div class='concept-box'><h3>💡 Real-World Analogy</h3>
<p>Looking up a name in a phone book: flipping every page = O(n), opening to the middle and halving = O(log n), knowing the exact page = O(1).</p></div>""",
        '# O(1) — Constant\ndef get_first(arr):\n    return arr[0]  # always 1 operation\n\n# O(n) — Linear\ndef find_max(arr):\n    max_val = arr[0]\n    for num in arr:\n        if num > max_val:\n            max_val = num\n    return max_val\n\n# O(n²) — Quadratic\ndef has_duplicate(arr):\n    for i in range(len(arr)):\n        for j in range(i + 1, len(arr)):\n            if arr[i] == arr[j]:\n                return True\n    return False\n\n# O(log n) — Logarithmic\ndef binary_search(arr, target):\n    low, high = 0, len(arr) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\n# Space complexity example\ndef fibonacci_memo(n, memo={}):\n    """O(n) time, O(n) space."""\n    if n in memo:\n        return memo[n]\n    if n <= 1:\n        return n\n    memo[n] = fibonacci_memo(n-1, memo) + fibonacci_memo(n-2, memo)\n    return memo[n]',
        "Analyze the time complexity of a function that checks if a string has all unique characters.",
        "Consider both brute force O(n²) and optimized O(n) with a set.", "",
        "fade-in", "intermediate", 15)
    add_quiz(db, l.id, "Big O Quiz", [
        ("What is the time complexity of binary search?", "O(n)", "O(n²)", "O(log n)", "O(1)", "c"),
        ("O(3n² + 5n + 100) simplifies to?", "O(3n²)", "O(n²)", "O(n² + n)", "O(100)", "b"),
        ("Which is faster for large inputs?", "O(n log n)", "O(n²)", "O(2ⁿ)", "They're equal", "a"),
    ])

    # ─── Module 2: Arrays & Strings ───────────────────
    m = add_module(db, c.id, "Arrays & Strings", "arrays-strings",
                   "Array techniques, two pointers, and sliding window", 1, "📊")

    l = add_lesson(db, m.id, 0, "Array Techniques", "array-techniques",
        """<h2>Essential Array Techniques</h2>
<h3>Key Patterns</h3>
<ul><li><strong>Two Pointers</strong> — left/right moving inward</li>
<li><strong>Sliding Window</strong> — fixed/variable size subarray</li>
<li><strong>Prefix Sum</strong> — cumulative sums for range queries</li>
<li><strong>Hash Map</strong> — O(1) lookup for seen values</li>
<li><strong>Frequency Count</strong> — counting occurrences</li></ul>
<div class='concept-box'><h3>💡 Two Pointers Pattern</h3>
<p>Use when array is sorted and you need to find pairs. Start with one pointer at each end, move inward based on comparison.</p></div>""",
        '# Two Sum (Hash Map approach) — O(n)\ndef two_sum(nums, target):\n    """Find indices of two numbers that add to target."""\n    seen = {}  # value -> index\n    for i, num in enumerate(nums):\n        complement = target - num\n        if complement in seen:\n            return [seen[complement], i]\n        seen[num] = i\n    return []\n\nprint(two_sum([2, 7, 11, 15], 9))  # [0, 1]\n\n# Two Pointers — Pair Sum in Sorted Array\ndef pair_sum_sorted(arr, target):\n    left, right = 0, len(arr) - 1\n    while left < right:\n        total = arr[left] + arr[right]\n        if total == target:\n            return [left, right]\n        elif total < target:\n            left += 1\n        else:\n            right -= 1\n    return []\n\n# Sliding Window — Max Sum of K elements\ndef max_subarray_sum(arr, k):\n    """Find max sum of k consecutive elements."""\n    window = sum(arr[:k])\n    max_sum = window\n    for i in range(k, len(arr)):\n        window += arr[i] - arr[i - k]  # slide window\n        max_sum = max(max_sum, window)\n    return max_sum\n\nprint(max_subarray_sum([1, 4, 2, 10, 2, 3, 1, 0, 20], 4))  # 24\n\n# Prefix Sum — Range sum queries O(1) after O(n) setup\ndef build_prefix_sum(arr):\n    prefix = [0] * (len(arr) + 1)\n    for i in range(len(arr)):\n        prefix[i + 1] = prefix[i] + arr[i]\n    return prefix\n\ndef range_sum(prefix, l, r):\n    return prefix[r + 1] - prefix[l]',
        "Implement a function that finds the longest substring without repeating characters.",
        "Use the sliding window technique with a set to track characters in the current window.", "",
        "scale-in", "intermediate", 25)

    l = add_lesson(db, m.id, 1, "String Algorithms", "string-algorithms",
        """<h2>String Algorithms</h2>
<h3>Common Problems</h3>
<ul><li>Palindrome checking</li>
<li>Anagram detection</li>
<li>String reversal</li>
<li>Pattern matching</li>
<li>String compression</li></ul>
<div class='concept-box'><h3>💡 Strings are Immutable</h3>
<p>In Python, strings can't be changed. Operations like concatenation create new strings. For building strings efficiently, use <code>list</code> and <code>"".join()</code>.</p></div>""",
        '# Palindrome check (two pointers)\ndef is_palindrome(s):\n    s = s.lower().replace(" ", "")\n    left, right = 0, len(s) - 1\n    while left < right:\n        if s[left] != s[right]:\n            return False\n        left += 1\n        right -= 1\n    return True\n\nprint(is_palindrome("A man a plan a canal Panama"))  # True\n\n# Anagram check\ndef are_anagrams(s1, s2):\n    from collections import Counter\n    return Counter(s1.lower()) == Counter(s2.lower())\n\nprint(are_anagrams("listen", "silent"))  # True\n\n# String compression\ndef compress(s):\n    """aabccccaaa → a2b1c4a3"""\n    result = []\n    count = 1\n    for i in range(1, len(s)):\n        if s[i] == s[i-1]:\n            count += 1\n        else:\n            result.append(f"{s[i-1]}{count}")\n            count = 1\n    result.append(f"{s[-1]}{count}")\n    compressed = "".join(result)\n    return compressed if len(compressed) < len(s) else s\n\nprint(compress("aabccccaaa"))  # "a2b1c4a3"\n\n# Reverse words in a sentence\ndef reverse_words(s):\n    return " ".join(s.split()[::-1])\n\nprint(reverse_words("Hello World"))  # "World Hello"',
        "Write a function that checks if one string is a rotation of another (e.g., 'abcde' and 'cdeab').",
        "Hint: if s2 is a rotation of s1, then s2 exists in s1+s1.", "",
        "fade-in", "intermediate", 20)

    # ─── Module 3: Linked Lists ───────────────────
    m = add_module(db, c.id, "Linked Lists", "linked-lists",
                   "Singly and doubly linked lists with operations", 2, "🔗")

    l = add_lesson(db, m.id, 0, "Singly Linked List", "singly-linked",
        """<h2>Singly Linked List</h2>
<p>A linked list stores elements in nodes connected by pointers. Each node has a <code>value</code> and a <code>next</code> pointer.</p>
<h3>Array vs Linked List</h3>
<table class='info-table'><tr><th>Operation</th><th>Array</th><th>Linked List</th></tr>
<tr><td>Access by index</td><td>O(1)</td><td>O(n)</td></tr>
<tr><td>Insert at head</td><td>O(n)</td><td>O(1)</td></tr>
<tr><td>Insert at tail</td><td>O(1)*</td><td>O(n) / O(1)**</td></tr>
<tr><td>Delete at head</td><td>O(n)</td><td>O(1)</td></tr>
<tr><td>Search</td><td>O(n)</td><td>O(n)</td></tr></table>
<p>*amortized  **with tail pointer</p>""",
        'class Node:\n    def __init__(self, data):\n        self.data = data\n        self.next = None\n\nclass LinkedList:\n    def __init__(self):\n        self.head = None\n\n    def append(self, data):\n        new_node = Node(data)\n        if not self.head:\n            self.head = new_node\n            return\n        current = self.head\n        while current.next:\n            current = current.next\n        current.next = new_node\n\n    def prepend(self, data):\n        new_node = Node(data)\n        new_node.next = self.head\n        self.head = new_node\n\n    def delete(self, data):\n        if not self.head:\n            return\n        if self.head.data == data:\n            self.head = self.head.next\n            return\n        current = self.head\n        while current.next:\n            if current.next.data == data:\n                current.next = current.next.next\n                return\n            current = current.next\n\n    def reverse(self):\n        prev = None\n        current = self.head\n        while current:\n            next_node = current.next\n            current.next = prev\n            prev = current\n            current = next_node\n        self.head = prev\n\n    def display(self):\n        elements = []\n        current = self.head\n        while current:\n            elements.append(str(current.data))\n            current = current.next\n        print(" → ".join(elements) + " → None")\n\n# Usage\nll = LinkedList()\nfor val in [1, 2, 3, 4, 5]:\n    ll.append(val)\nll.display()   # 1 → 2 → 3 → 4 → 5 → None\nll.reverse()\nll.display()   # 5 → 4 → 3 → 2 → 1 → None',
        "Implement a method to detect if a linked list has a cycle (Floyd's algorithm).",
        "Use two pointers: slow (1 step) and fast (2 steps). If they meet, there's a cycle.", "",
        "scale-in", "intermediate", 20)
    add_quiz(db, l.id, "Linked List Quiz", [
        ("What is the time to insert at the head?", "O(n)", "O(1)", "O(log n)", "O(n²)", "b"),
        ("How do you detect a cycle?", "Count nodes", "Floyd's algorithm (two pointers)", "Reverse the list", "Use recursion", "b"),
        ("What does each node contain?", "Just data", "Data and previous", "Data and next", "Index and data", "c"),
    ])

    # ─── Module 4: Stacks & Queues ───────────────────
    m = add_module(db, c.id, "Stacks & Queues", "stacks-queues",
                   "LIFO and FIFO data structures with applications", 3, "📚")

    l = add_lesson(db, m.id, 0, "Stack Implementation", "stacks",
        """<h2>Stack — Last In, First Out (LIFO)</h2>
<p>Think of a stack of plates: you add and remove from the top only.</p>
<h3>Operations</h3>
<table class='info-table'><tr><th>Operation</th><th>Description</th><th>Time</th></tr>
<tr><td><code>push()</code></td><td>Add to top</td><td>O(1)</td></tr>
<tr><td><code>pop()</code></td><td>Remove from top</td><td>O(1)</td></tr>
<tr><td><code>peek()</code></td><td>View top element</td><td>O(1)</td></tr>
<tr><td><code>is_empty()</code></td><td>Check if empty</td><td>O(1)</td></tr></table>
<h3>Applications</h3>
<ul><li>Undo/Redo operations</li>
<li>Browser history (back button)</li>
<li>Balanced parentheses checking</li>
<li>Function call stack</li></ul>""",
        'class Stack:\n    def __init__(self):\n        self._items = []\n\n    def push(self, item):\n        self._items.append(item)\n\n    def pop(self):\n        if self.is_empty():\n            raise IndexError("Pop from empty stack")\n        return self._items.pop()\n\n    def peek(self):\n        if self.is_empty():\n            raise IndexError("Peek from empty stack")\n        return self._items[-1]\n\n    def is_empty(self):\n        return len(self._items) == 0\n\n    def __len__(self):\n        return len(self._items)\n\n# Application: Balanced Parentheses\ndef is_balanced(expression):\n    stack = Stack()\n    pairs = {")": "(", "}": "{", "]": "["}\n    for char in expression:\n        if char in "({[":\n            stack.push(char)\n        elif char in ")}""]":\n            if stack.is_empty() or stack.pop() != pairs[char]:\n                return False\n    return stack.is_empty()\n\nprint(is_balanced("{[()]}"))   # True\nprint(is_balanced("{[(])}"))   # False\nprint(is_balanced("((()))"))   # True\n\n# Application: Reverse a string\ndef reverse_string(s):\n    stack = Stack()\n    for char in s:\n        stack.push(char)\n    result = []\n    while not stack.is_empty():\n        result.append(stack.pop())\n    return "".join(result)\n\nprint(reverse_string("hello"))  # "olleh"',
        "Implement a min-stack that supports push, pop, and getMin, all in O(1) time.",
        "Maintain a parallel stack tracking the minimum at each level.", "",
        "fade-in", "intermediate", 20)

    l = add_lesson(db, m.id, 1, "Queue & Deque", "queues",
        """<h2>Queue — First In, First Out (FIFO)</h2>
<p>Think of a line at a store: first person in line is served first.</p>
<h3>Operations</h3>
<table class='info-table'><tr><th>Operation</th><th>Description</th><th>Time</th></tr>
<tr><td><code>enqueue()</code></td><td>Add to rear</td><td>O(1)</td></tr>
<tr><td><code>dequeue()</code></td><td>Remove from front</td><td>O(1)</td></tr>
<tr><td><code>front()</code></td><td>View front element</td><td>O(1)</td></tr></table>
<h3>Applications</h3>
<ul><li>BFS (Breadth-First Search)</li>
<li>Task scheduling (printers, CPU)</li>
<li>Message queues (RabbitMQ, SQS)</li></ul>""",
        'from collections import deque\n\n# Queue using deque (efficient)\nclass Queue:\n    def __init__(self):\n        self._items = deque()\n\n    def enqueue(self, item):\n        self._items.append(item)\n\n    def dequeue(self):\n        if self.is_empty():\n            raise IndexError("Dequeue from empty queue")\n        return self._items.popleft()\n\n    def front(self):\n        if self.is_empty():\n            raise IndexError("Front from empty queue")\n        return self._items[0]\n\n    def is_empty(self):\n        return len(self._items) == 0\n\n    def __len__(self):\n        return len(self._items)\n\n# Application: BFS Level-Order Traversal\ndef bfs_levels(graph, start):\n    visited = {start}\n    queue = deque([start])\n    levels = []\n    while queue:\n        level_size = len(queue)\n        level = []\n        for _ in range(level_size):\n            node = queue.popleft()\n            level.append(node)\n            for neighbor in graph.get(node, []):\n                if neighbor not in visited:\n                    visited.add(neighbor)\n                    queue.append(neighbor)\n        levels.append(level)\n    return levels\n\ngraph = {\n    "A": ["B", "C"],\n    "B": ["D", "E"],\n    "C": ["F"],\n    "D": [], "E": [], "F": []\n}\nprint(bfs_levels(graph, "A"))  # [["A"], ["B", "C"], ["D", "E", "F"]]',
        "Implement a circular queue with a fixed capacity.",
        "Use an array with front and rear pointers that wrap around using modulo.", "",
        "slide-up", "intermediate", 20)

    # ─── Module 5: Trees ───────────────────
    m = add_module(db, c.id, "Trees", "trees",
                   "Binary trees, BST, and tree traversals", 4, "🌳")

    l = add_lesson(db, m.id, 0, "Binary Search Tree", "bst",
        """<h2>Binary Search Tree (BST)</h2>
<p>A tree where for each node: left children < node < right children.</p>
<h3>Operations</h3>
<table class='info-table'><tr><th>Operation</th><th>Average</th><th>Worst (skewed)</th></tr>
<tr><td>Search</td><td>O(log n)</td><td>O(n)</td></tr>
<tr><td>Insert</td><td>O(log n)</td><td>O(n)</td></tr>
<tr><td>Delete</td><td>O(log n)</td><td>O(n)</td></tr></table>
<h3>Traversals</h3>
<ul><li><strong>In-order</strong> (Left, Root, Right) — sorted order!</li>
<li><strong>Pre-order</strong> (Root, Left, Right) — copy tree</li>
<li><strong>Post-order</strong> (Left, Right, Root) — delete tree</li>
<li><strong>Level-order</strong> (BFS) — breadth first</li></ul>""",
        'class TreeNode:\n    def __init__(self, val):\n        self.val = val\n        self.left = None\n        self.right = None\n\nclass BST:\n    def __init__(self):\n        self.root = None\n\n    def insert(self, val):\n        self.root = self._insert(self.root, val)\n\n    def _insert(self, node, val):\n        if not node:\n            return TreeNode(val)\n        if val < node.val:\n            node.left = self._insert(node.left, val)\n        elif val > node.val:\n            node.right = self._insert(node.right, val)\n        return node\n\n    def search(self, val):\n        return self._search(self.root, val)\n\n    def _search(self, node, val):\n        if not node or node.val == val:\n            return node\n        if val < node.val:\n            return self._search(node.left, val)\n        return self._search(node.right, val)\n\n    def inorder(self):\n        result = []\n        self._inorder(self.root, result)\n        return result\n\n    def _inorder(self, node, result):\n        if node:\n            self._inorder(node.left, result)\n            result.append(node.val)\n            self._inorder(node.right, result)\n\n# Usage\ntree = BST()\nfor val in [8, 3, 10, 1, 6, 14, 4, 7, 13]:\n    tree.insert(val)\n\nprint(tree.inorder())  # [1, 3, 4, 6, 7, 8, 10, 13, 14] — sorted!\nprint(tree.search(6).val)  # 6\nprint(tree.search(99))     # None',
        "Implement a method to find the height of a binary tree.",
        "Use recursion: height = 1 + max(height(left), height(right)). Base case: None → -1.", "",
        "scale-in", "advanced", 25)

    # ─── Module 6: Sorting & Searching ───────────────────
    m = add_module(db, c.id, "Sorting & Searching", "sorting",
                   "Classic sorting algorithms and binary search", 5, "🔍")

    l = add_lesson(db, m.id, 0, "Sorting Algorithms", "sorting-algos",
        """<h2>Sorting Algorithms Comparison</h2>
<table class='info-table'><tr><th>Algorithm</th><th>Best</th><th>Average</th><th>Worst</th><th>Space</th><th>Stable?</th></tr>
<tr><td>Bubble Sort</td><td>O(n)</td><td>O(n²)</td><td>O(n²)</td><td>O(1)</td><td>✅</td></tr>
<tr><td>Selection Sort</td><td>O(n²)</td><td>O(n²)</td><td>O(n²)</td><td>O(1)</td><td>❌</td></tr>
<tr><td>Insertion Sort</td><td>O(n)</td><td>O(n²)</td><td>O(n²)</td><td>O(1)</td><td>✅</td></tr>
<tr><td>Merge Sort</td><td>O(n log n)</td><td>O(n log n)</td><td>O(n log n)</td><td>O(n)</td><td>✅</td></tr>
<tr><td>Quick Sort</td><td>O(n log n)</td><td>O(n log n)</td><td>O(n²)</td><td>O(log n)</td><td>❌</td></tr>
<tr><td>Python sorted()</td><td>O(n)</td><td>O(n log n)</td><td>O(n log n)</td><td>O(n)</td><td>✅</td></tr></table>
<div class='concept-box'><h3>💡 When to Use What</h3>
<p><strong>Small data</strong> → Insertion Sort. <strong>Guaranteed O(n log n)</strong> → Merge Sort. <strong>General purpose</strong> → Quick Sort. <strong>Nearly sorted</strong> → Insertion Sort.</p></div>""",
        '# Merge Sort — O(n log n), stable\ndef merge_sort(arr):\n    if len(arr) <= 1:\n        return arr\n    mid = len(arr) // 2\n    left = merge_sort(arr[:mid])\n    right = merge_sort(arr[mid:])\n    return merge(left, right)\n\ndef merge(left, right):\n    result = []\n    i = j = 0\n    while i < len(left) and j < len(right):\n        if left[i] <= right[j]:\n            result.append(left[i])\n            i += 1\n        else:\n            result.append(right[j])\n            j += 1\n    result.extend(left[i:])\n    result.extend(right[j:])\n    return result\n\n# Quick Sort — O(n log n) average\ndef quick_sort(arr):\n    if len(arr) <= 1:\n        return arr\n    pivot = arr[len(arr) // 2]\n    left = [x for x in arr if x < pivot]\n    middle = [x for x in arr if x == pivot]\n    right = [x for x in arr if x > pivot]\n    return quick_sort(left) + middle + quick_sort(right)\n\n# Binary Search — O(log n)\ndef binary_search(arr, target):\n    low, high = 0, len(arr) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if arr[mid] == target:\n            return mid\n        elif arr[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1\n\n# Testing\narr = [38, 27, 43, 3, 9, 82, 10]\nprint(merge_sort(arr))   # [3, 9, 10, 27, 38, 43, 82]\nprint(quick_sort(arr))   # [3, 9, 10, 27, 38, 43, 82]',
        "Implement insertion sort and test it with a random array of 20 numbers.",
        "Build the sorted portion from left to right, inserting each element in its correct position.", "",
        "fade-in", "intermediate", 20)
    add_quiz(db, l.id, "Sorting Quiz", [
        ("Which sort is best for nearly sorted data?", "Merge sort", "Quick sort", "Insertion sort", "Selection sort", "c"),
        ("Which sort guarantees O(n log n) worst case?", "Quick sort", "Merge sort", "Bubble sort", "Insertion sort", "b"),
        ("What does 'stable sort' mean?", "Never crashes", "Preserves order of equal elements", "Uses O(1) space", "Always O(n log n)", "b"),
    ])

    # ─── Module 7: Graphs ───────────────────
    m = add_module(db, c.id, "Graph Algorithms", "graphs",
                   "Graph representations, BFS, DFS, and shortest paths", 6, "🕸️")

    l = add_lesson(db, m.id, 0, "Graph Basics & Traversal", "graph-basics",
        """<h2>Graph Data Structure</h2>
<h3>Representations</h3>
<ul><li><strong>Adjacency List</strong> (dict of lists) — space efficient for sparse graphs</li>
<li><strong>Adjacency Matrix</strong> (2D array) — fast edge lookups</li></ul>
<h3>BFS vs DFS</h3>
<table class='info-table'><tr><th>Feature</th><th>BFS</th><th>DFS</th></tr>
<tr><td>Data Structure</td><td>Queue</td><td>Stack/Recursion</td></tr>
<tr><td>Explores</td><td>Level by level</td><td>As deep as possible</td></tr>
<tr><td>Shortest Path?</td><td>Yes (unweighted)</td><td>No</td></tr>
<tr><td>Space</td><td>O(width)</td><td>O(depth)</td></tr></table>""",
        'from collections import deque\n\n# Graph as adjacency list\nclass Graph:\n    def __init__(self):\n        self.graph = {}\n\n    def add_edge(self, u, v, directed=False):\n        self.graph.setdefault(u, []).append(v)\n        if not directed:\n            self.graph.setdefault(v, []).append(u)\n\n    def bfs(self, start):\n        visited = {start}\n        queue = deque([start])\n        order = []\n        while queue:\n            node = queue.popleft()\n            order.append(node)\n            for neighbor in self.graph.get(node, []):\n                if neighbor not in visited:\n                    visited.add(neighbor)\n                    queue.append(neighbor)\n        return order\n\n    def dfs(self, start, visited=None):\n        if visited is None:\n            visited = set()\n        visited.add(start)\n        result = [start]\n        for neighbor in self.graph.get(start, []):\n            if neighbor not in visited:\n                result.extend(self.dfs(neighbor, visited))\n        return result\n\n    def has_path(self, start, end):\n        visited = set()\n        queue = deque([start])\n        while queue:\n            node = queue.popleft()\n            if node == end:\n                return True\n            visited.add(node)\n            for neighbor in self.graph.get(node, []):\n                if neighbor not in visited:\n                    queue.append(neighbor)\n        return False\n\n# Usage\ng = Graph()\nfor u, v in [("A","B"), ("A","C"), ("B","D"), ("C","D"), ("D","E")]:\n    g.add_edge(u, v)\n\nprint(g.bfs("A"))  # [A, B, C, D, E]\nprint(g.dfs("A"))  # [A, B, D, C, E]\nprint(g.has_path("A", "E"))  # True',
        "Implement a function to detect if an undirected graph has a cycle.",
        "Use DFS. If you visit an already-visited node that isn't the parent, there's a cycle.", "",
        "scale-in", "advanced", 25)

    return c
