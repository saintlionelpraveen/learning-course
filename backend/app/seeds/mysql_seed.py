"""MySQL Course — Comprehensive seed data (GeeksforGeeks-style)."""
from ..models.course import Course
from .helpers import add_module, add_lesson, add_quiz


def seed_mysql(db):
    c = Course(title="MySQL — Database Management", slug="mysql", icon="🗄️", color="#00758F",
               description="Master MySQL from basics to advanced queries. Learn database design, CRUD operations, joins, indexing, and stored procedures.",
               difficulty="Beginner to Advanced", estimated_hours=30)
    db.add(c); db.flush()

    # ─── Module 1: Database Basics ───────────────────
    m = add_module(db, c.id, "Database Fundamentals", "fundamentals",
                   "What are databases, SQL basics, and MySQL setup", 0, "📋")

    l = add_lesson(db, m.id, 0, "Introduction to Databases", "intro-databases",
        """<h2>What is a Database?</h2>
<p>A <strong>database</strong> is an organized collection of structured data stored electronically.</p>
<h3>Types of Databases</h3>
<table class='info-table'><tr><th>Type</th><th>Examples</th><th>Best For</th></tr>
<tr><td>Relational (SQL)</td><td>MySQL, PostgreSQL, SQLite</td><td>Structured data with relationships</td></tr>
<tr><td>Document (NoSQL)</td><td>MongoDB, CouchDB</td><td>Flexible, schema-less data</td></tr>
<tr><td>Key-Value</td><td>Redis, DynamoDB</td><td>Caching, sessions</td></tr>
<tr><td>Graph</td><td>Neo4j, ArangoDB</td><td>Relationships (social networks)</td></tr></table>
<h3>Why MySQL?</h3>
<ul><li>Most popular open-source RDBMS</li>
<li>Used by Facebook, Twitter, YouTube, Netflix</li>
<li>Excellent performance and reliability</li>
<li>Free Community Edition</li></ul>
<h3>RDBMS Concepts</h3>
<ul><li><strong>Table</strong> — rows and columns (like a spreadsheet)</li>
<li><strong>Row</strong> — one record (also called a tuple)</li>
<li><strong>Column</strong> — one attribute (field)</li>
<li><strong>Primary Key</strong> — unique identifier for each row</li>
<li><strong>Foreign Key</strong> — links to another table's primary key</li></ul>
<div class='concept-box'><h3>💡 Real-World Analogy</h3>
<p>A relational database is like a filing cabinet: each drawer is a table, each folder is a row, and the labels on each folder are columns.</p></div>""",
        '-- Create a database\nCREATE DATABASE IF NOT EXISTS school;\nUSE school;\n\n-- Create a table\nCREATE TABLE students (\n    id INT AUTO_INCREMENT PRIMARY KEY,\n    name VARCHAR(100) NOT NULL,\n    email VARCHAR(150) UNIQUE,\n    age INT CHECK (age >= 16 AND age <= 100),\n    gpa DECIMAL(3,2) DEFAULT 0.00,\n    enrolled_date DATE DEFAULT (CURRENT_DATE),\n    is_active BOOLEAN DEFAULT TRUE\n);\n\n-- Show tables and structure\nSHOW TABLES;\nDESCRIBE students;\nSHOW CREATE TABLE students;',
        "Create a database called 'company' with an 'employees' table with appropriate columns.",
        "Include id (primary key), name, email (unique), department, salary, and hire_date columns.", "",
        "fade-in", "beginner", 10)
    add_quiz(db, l.id, "Database Basics Quiz", [
        ("What does SQL stand for?", "Simple Query Language", "Structured Query Language", "Standard Query Language", "Server Query Language", "b"),
        ("What uniquely identifies each row?", "Foreign Key", "Index", "Primary Key", "Unique Key", "c"),
        ("Which is a NoSQL database?", "MySQL", "PostgreSQL", "MongoDB", "SQLite", "c"),
    ])

    l = add_lesson(db, m.id, 1, "MySQL Data Types", "data-types",
        """<h2>MySQL Data Types</h2>
<h3>Numeric Types</h3>
<table class='info-table'><tr><th>Type</th><th>Size</th><th>Range</th></tr>
<tr><td><code>TINYINT</code></td><td>1 byte</td><td>-128 to 127</td></tr>
<tr><td><code>INT</code></td><td>4 bytes</td><td>-2.1B to 2.1B</td></tr>
<tr><td><code>BIGINT</code></td><td>8 bytes</td><td>±9.2 quintillion</td></tr>
<tr><td><code>DECIMAL(M,D)</code></td><td>Variable</td><td>Exact (for money!)</td></tr>
<tr><td><code>FLOAT / DOUBLE</code></td><td>4/8 bytes</td><td>Approximate</td></tr></table>
<h3>String Types</h3>
<table class='info-table'><tr><th>Type</th><th>Max Length</th><th>Use For</th></tr>
<tr><td><code>CHAR(N)</code></td><td>255</td><td>Fixed-length (codes, flags)</td></tr>
<tr><td><code>VARCHAR(N)</code></td><td>65,535</td><td>Variable-length text</td></tr>
<tr><td><code>TEXT</code></td><td>64 KB</td><td>Long text (articles)</td></tr>
<tr><td><code>ENUM</code></td><td>—</td><td>One of listed values</td></tr></table>
<h3>Date/Time Types</h3>
<p><code>DATE</code>, <code>TIME</code>, <code>DATETIME</code>, <code>TIMESTAMP</code>, <code>YEAR</code></p>
<div class='concept-box'><h3>⚠️ Use DECIMAL for Money!</h3>
<p>Never use FLOAT for currency — <code>0.1 + 0.2 ≠ 0.3</code> with floating point! Use <code>DECIMAL(10,2)</code>.</p></div>""",
        '-- Numeric types\nCREATE TABLE products (\n    id INT AUTO_INCREMENT PRIMARY KEY,\n    name VARCHAR(200) NOT NULL,\n    price DECIMAL(10,2) NOT NULL,       -- exact for money\n    quantity INT UNSIGNED DEFAULT 0,     -- no negatives\n    weight FLOAT,                        -- approximate OK\n    rating DECIMAL(2,1) CHECK (rating BETWEEN 0 AND 5)\n);\n\n-- String types\nCREATE TABLE profiles (\n    id INT AUTO_INCREMENT PRIMARY KEY,\n    username VARCHAR(50) UNIQUE NOT NULL,\n    bio TEXT,\n    gender ENUM("male", "female", "other"),\n    country_code CHAR(2),              -- fixed 2 chars\n    phone VARCHAR(20)\n);\n\n-- Date/Time types\nCREATE TABLE events (\n    id INT AUTO_INCREMENT PRIMARY KEY,\n    title VARCHAR(200) NOT NULL,\n    event_date DATE NOT NULL,\n    start_time TIME,\n    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n                ON UPDATE CURRENT_TIMESTAMP\n);',
        "Design a table for a library system with appropriate data types for books.",
        "Use VARCHAR for title/author, INT for pages, DECIMAL for price, DATE for publish_date.", "",
        "slide-up", "beginner", 10)

    # ─── Module 2: CRUD Operations ───────────────────
    m = add_module(db, c.id, "CRUD Operations", "crud",
                   "INSERT, SELECT, UPDATE, DELETE — the four essential operations", 1, "✏️")

    l = add_lesson(db, m.id, 0, "INSERT & SELECT", "insert-select",
        """<h2>INSERT — Adding Data</h2>
<h3>Insert Methods</h3>
<ul><li>Single row insert</li>
<li>Multi-row insert</li>
<li>INSERT ... SELECT (from another table)</li>
<li>INSERT ... ON DUPLICATE KEY UPDATE</li></ul>
<h2>SELECT — Reading Data</h2>
<h3>Clauses</h3>
<p><code>SELECT</code> → <code>FROM</code> → <code>WHERE</code> → <code>GROUP BY</code> → <code>HAVING</code> → <code>ORDER BY</code> → <code>LIMIT</code></p>""",
        '-- Insert single row\nINSERT INTO students (name, email, age, gpa)\nVALUES ("Alice Johnson", "alice@email.com", 20, 3.85);\n\n-- Insert multiple rows\nINSERT INTO students (name, email, age, gpa) VALUES\n    ("Bob Smith", "bob@email.com", 22, 3.60),\n    ("Charlie Brown", "charlie@email.com", 19, 3.92),\n    ("Diana Prince", "diana@email.com", 21, 3.78);\n\n-- Select all columns\nSELECT * FROM students;\n\n-- Select specific columns\nSELECT name, email, gpa FROM students;\n\n-- WHERE clause with conditions\nSELECT name, gpa FROM students\nWHERE gpa >= 3.8 AND age < 22;\n\n-- Pattern matching\nSELECT * FROM students WHERE name LIKE "A%";     -- starts with A\nSELECT * FROM students WHERE email LIKE "%@gmail%"; -- contains gmail\n\n-- IN, BETWEEN, IS NULL\nSELECT * FROM students WHERE age IN (19, 20, 21);\nSELECT * FROM students WHERE gpa BETWEEN 3.5 AND 4.0;\nSELECT * FROM students WHERE email IS NOT NULL;\n\n-- ORDER BY and LIMIT\nSELECT name, gpa FROM students\nORDER BY gpa DESC\nLIMIT 5;\n\n-- Aliases\nSELECT name AS student_name, gpa AS grade_point\nFROM students\nWHERE gpa > 3.5;',
        "Insert 5 employees into a table and write a query to find all employees earning above $50,000.",
        "Use INSERT INTO ... VALUES for inserts, SELECT ... WHERE salary > 50000 for the query.", "",
        "fade-in", "beginner", 15)
    add_quiz(db, l.id, "CRUD Quiz", [
        ("Which clause filters rows?", "SELECT", "FROM", "WHERE", "ORDER BY", "c"),
        ("How do you sort results descending?", "ORDER BY col", "ORDER BY col ASC", "ORDER BY col DESC", "SORT BY col DESC", "c"),
        ("Which limits results to N rows?", "TOP N", "LIMIT N", "FIRST N", "FETCH N", "b"),
    ])

    l = add_lesson(db, m.id, 1, "UPDATE & DELETE", "update-delete",
        """<h2>UPDATE — Modifying Data</h2>
<p>Always use <code>WHERE</code> with UPDATE/DELETE — without it, ALL rows are affected!</p>
<h3>Safety Tip</h3>
<p>Run a <code>SELECT</code> with the same <code>WHERE</code> first to verify which rows will be affected.</p>
<h2>DELETE vs TRUNCATE vs DROP</h2>
<table class='info-table'><tr><th>Command</th><th>Effect</th><th>Recovery?</th></tr>
<tr><td><code>DELETE</code></td><td>Remove specific rows</td><td>Can rollback</td></tr>
<tr><td><code>TRUNCATE</code></td><td>Remove ALL rows (fast)</td><td>Can't rollback</td></tr>
<tr><td><code>DROP</code></td><td>Delete entire table</td><td>Can't rollback</td></tr></table>""",
        '-- UPDATE single column\nUPDATE students SET gpa = 3.95\nWHERE name = "Alice Johnson";\n\n-- UPDATE multiple columns\nUPDATE students\nSET gpa = 3.90, is_active = TRUE\nWHERE email = "bob@email.com";\n\n-- UPDATE with calculation\nUPDATE products\nSET price = price * 1.10  -- 10% price increase\nWHERE category = "Electronics";\n\n-- Conditional UPDATE with CASE\nUPDATE students\nSET gpa = CASE\n    WHEN gpa >= 3.9 THEN gpa + 0.05\n    WHEN gpa >= 3.5 THEN gpa + 0.10\n    ELSE gpa + 0.15\nEND\nWHERE is_active = TRUE;\n\n-- DELETE specific rows\nDELETE FROM students\nWHERE is_active = FALSE AND age > 30;\n\n-- Delete with subquery\nDELETE FROM orders\nWHERE customer_id IN (\n    SELECT id FROM customers WHERE status = "inactive"\n);\n\n-- SAFETY: always SELECT first!\nSELECT * FROM students WHERE gpa < 2.0;  -- review first\nDELETE FROM students WHERE gpa < 2.0;    -- then delete\n\n-- TRUNCATE (remove all rows, reset auto_increment)\nTRUNCATE TABLE temp_logs;',
        "Write queries to give a 15% raise to employees in 'Engineering' and delete inactive employees.",
        "Use UPDATE ... SET salary = salary * 1.15 WHERE department = 'Engineering'. Always use WHERE!", "",
        "scale-in", "beginner", 15)

    # ─── Module 3: Joins ───────────────────
    m = add_module(db, c.id, "Joins & Relationships", "joins",
                   "Combine data from multiple tables", 2, "🔗")

    l = add_lesson(db, m.id, 0, "Types of Joins", "join-types",
        """<h2>SQL Joins</h2>
<p>Joins combine rows from two or more tables based on a related column.</p>
<h3>Join Types</h3>
<table class='info-table'><tr><th>Join</th><th>Returns</th><th>Nulls?</th></tr>
<tr><td><code>INNER JOIN</code></td><td>Matching rows in BOTH tables</td><td>No</td></tr>
<tr><td><code>LEFT JOIN</code></td><td>ALL left + matching right</td><td>Right can be NULL</td></tr>
<tr><td><code>RIGHT JOIN</code></td><td>ALL right + matching left</td><td>Left can be NULL</td></tr>
<tr><td><code>FULL OUTER JOIN</code></td><td>ALL from both tables</td><td>Both can be NULL</td></tr>
<tr><td><code>CROSS JOIN</code></td><td>Cartesian product</td><td>No</td></tr>
<tr><td><code>SELF JOIN</code></td><td>Table joined with itself</td><td>Depends</td></tr></table>
<div class='concept-box'><h3>💡 Choosing the Right Join</h3>
<p><strong>INNER</strong>: Only matched data. <strong>LEFT</strong>: All primary records + optional related. <strong>RIGHT</strong>: Rarely used (swap tables and use LEFT). </p></div>""",
        '-- Setup tables\nCREATE TABLE departments (\n    id INT PRIMARY KEY AUTO_INCREMENT,\n    name VARCHAR(100) NOT NULL\n);\n\nCREATE TABLE employees (\n    id INT PRIMARY KEY AUTO_INCREMENT,\n    name VARCHAR(100) NOT NULL,\n    dept_id INT,\n    salary DECIMAL(10,2),\n    FOREIGN KEY (dept_id) REFERENCES departments(id)\n);\n\nINSERT INTO departments VALUES (1,"Engineering"), (2,"Marketing"), (3,"HR"), (4,"Finance");\nINSERT INTO employees (name, dept_id, salary) VALUES\n    ("Alice", 1, 95000), ("Bob", 1, 88000),\n    ("Charlie", 2, 72000), ("Diana", NULL, 65000);\n\n-- INNER JOIN (only matching)\nSELECT e.name, d.name AS department, e.salary\nFROM employees e\nINNER JOIN departments d ON e.dept_id = d.id;\n-- Diana excluded (no dept_id)\n\n-- LEFT JOIN (all employees + dept info)\nSELECT e.name, COALESCE(d.name, "Unassigned") AS department\nFROM employees e\nLEFT JOIN departments d ON e.dept_id = d.id;\n-- Diana included with "Unassigned"\n\n-- Find departments with NO employees\nSELECT d.name\nFROM departments d\nLEFT JOIN employees e ON d.id = e.dept_id\nWHERE e.id IS NULL;\n-- Returns: HR, Finance\n\n-- Self Join (find employees earning more than avg of their dept)\nSELECT e.name, e.salary, d.name AS dept\nFROM employees e\nJOIN departments d ON e.dept_id = d.id\nWHERE e.salary > (\n    SELECT AVG(salary) FROM employees WHERE dept_id = e.dept_id\n);',
        "Write a query to list all students and their enrolled courses using a junction table.",
        "Use two JOINs: students → enrollments → courses.", "",
        "scale-in", "intermediate", 20)
    add_quiz(db, l.id, "Joins Quiz", [
        ("Which join returns ONLY matching rows?", "LEFT JOIN", "RIGHT JOIN", "INNER JOIN", "FULL JOIN", "c"),
        ("LEFT JOIN includes all rows from which table?", "Right table", "Left table", "Both tables", "Neither", "b"),
        ("How do you find rows with no match in the other table?", "WHERE col = NULL", "WHERE col IS NULL", "WHERE col == NULL", "HAVING col = NULL", "b"),
    ])

    # ─── Module 4: Aggregate Functions ───────────────────
    m = add_module(db, c.id, "Aggregation & Grouping", "aggregation",
                   "GROUP BY, HAVING, and aggregate functions", 3, "📊")

    l = add_lesson(db, m.id, 0, "Aggregate Functions & GROUP BY", "aggregates",
        """<h2>SQL Aggregate Functions</h2>
<table class='info-table'><tr><th>Function</th><th>Purpose</th><th>Example</th></tr>
<tr><td><code>COUNT()</code></td><td>Number of rows</td><td><code>COUNT(*)</code></td></tr>
<tr><td><code>SUM()</code></td><td>Total</td><td><code>SUM(salary)</code></td></tr>
<tr><td><code>AVG()</code></td><td>Average</td><td><code>AVG(gpa)</code></td></tr>
<tr><td><code>MIN()</code></td><td>Minimum</td><td><code>MIN(price)</code></td></tr>
<tr><td><code>MAX()</code></td><td>Maximum</td><td><code>MAX(salary)</code></td></tr></table>
<h3>WHERE vs HAVING</h3>
<ul><li><code>WHERE</code> — filters rows BEFORE grouping</li>
<li><code>HAVING</code> — filters groups AFTER aggregation</li></ul>""",
        '-- Count employees per department\nSELECT d.name, COUNT(e.id) AS employee_count\nFROM departments d\nLEFT JOIN employees e ON d.id = e.dept_id\nGROUP BY d.name\nORDER BY employee_count DESC;\n\n-- Department salary stats\nSELECT d.name AS department,\n       COUNT(e.id) AS num_employees,\n       ROUND(AVG(e.salary), 2) AS avg_salary,\n       MIN(e.salary) AS min_salary,\n       MAX(e.salary) AS max_salary,\n       SUM(e.salary) AS total_payroll\nFROM departments d\nJOIN employees e ON d.id = e.dept_id\nGROUP BY d.name;\n\n-- HAVING (filter after grouping)\nSELECT d.name, AVG(e.salary) AS avg_salary\nFROM departments d\nJOIN employees e ON d.id = e.dept_id\nGROUP BY d.name\nHAVING AVG(e.salary) > 80000;\n\n-- Combined WHERE + HAVING\nSELECT d.name, COUNT(*) AS count\nFROM employees e\nJOIN departments d ON e.dept_id = d.id\nWHERE e.is_active = TRUE           -- filter rows first\nGROUP BY d.name\nHAVING COUNT(*) >= 3               -- then filter groups\nORDER BY count DESC;',
        "Write a query to find categories with more than 10 products and average price above $50.",
        "Use GROUP BY category, HAVING COUNT(*) > 10 AND AVG(price) > 50.", "",
        "fade-in", "intermediate", 20)

    # ─── Module 5: Subqueries & Advanced SELECT ───────────────────
    m = add_module(db, c.id, "Subqueries & Window Functions", "subqueries",
                   "Nested queries, CTEs, and window functions", 4, "🔍")

    l = add_lesson(db, m.id, 0, "Subqueries & CTEs", "subqueries-ctes",
        """<h2>Subqueries</h2>
<p>A query nested inside another query. Can appear in SELECT, FROM, or WHERE.</p>
<h3>Types</h3>
<ul><li><strong>Scalar subquery</strong> — returns single value</li>
<li><strong>Row subquery</strong> — returns single row</li>
<li><strong>Table subquery</strong> — returns a table (used in FROM)</li>
<li><strong>Correlated subquery</strong> — references outer query</li></ul>
<h3>CTEs (Common Table Expressions)</h3>
<p>Named temporary result sets using <code>WITH</code>. More readable than nested subqueries.</p>""",
        '-- Scalar subquery in WHERE\nSELECT name, salary\nFROM employees\nWHERE salary > (SELECT AVG(salary) FROM employees);\n\n-- IN subquery\nSELECT name FROM employees\nWHERE dept_id IN (\n    SELECT id FROM departments WHERE name LIKE "%Engineering%"\n);\n\n-- Correlated subquery\nSELECT e.name, e.salary, e.dept_id\nFROM employees e\nWHERE e.salary = (\n    SELECT MAX(salary)\n    FROM employees\n    WHERE dept_id = e.dept_id  -- references outer query\n);\n\n-- CTE (Common Table Expression)\nWITH dept_stats AS (\n    SELECT dept_id, AVG(salary) AS avg_salary, COUNT(*) AS emp_count\n    FROM employees\n    GROUP BY dept_id\n)\nSELECT d.name, ds.avg_salary, ds.emp_count\nFROM dept_stats ds\nJOIN departments d ON ds.dept_id = d.id\nWHERE ds.emp_count > 5;\n\n-- Recursive CTE (organizational chart)\nWITH RECURSIVE org_chart AS (\n    -- Base case: CEO (no manager)\n    SELECT id, name, manager_id, 1 AS level\n    FROM employees WHERE manager_id IS NULL\n    UNION ALL\n    -- Recursive: employees under previous level\n    SELECT e.id, e.name, e.manager_id, oc.level + 1\n    FROM employees e\n    JOIN org_chart oc ON e.manager_id = oc.id\n)\nSELECT REPEAT("  ", level - 1) || name AS hierarchy\nFROM org_chart\nORDER BY level, name;',
        "Write a CTE that ranks employees by salary within each department.",
        "Use WITH to create the CTE, then SELECT from it with a WHERE filter.", "",
        "scale-in", "advanced", 25)

    l = add_lesson(db, m.id, 1, "Window Functions", "window-functions",
        """<h2>Window Functions</h2>
<p>Perform calculations across a set of rows related to the current row — without collapsing them like GROUP BY.</p>
<h3>Key Window Functions</h3>
<table class='info-table'><tr><th>Function</th><th>Purpose</th></tr>
<tr><td><code>ROW_NUMBER()</code></td><td>Unique row number</td></tr>
<tr><td><code>RANK()</code></td><td>Rank with gaps on ties</td></tr>
<tr><td><code>DENSE_RANK()</code></td><td>Rank without gaps</td></tr>
<tr><td><code>LAG(col, N)</code></td><td>Previous row's value</td></tr>
<tr><td><code>LEAD(col, N)</code></td><td>Next row's value</td></tr>
<tr><td><code>SUM() OVER</code></td><td>Running total</td></tr>
<tr><td><code>AVG() OVER</code></td><td>Moving average</td></tr></table>""",
        '-- ROW_NUMBER: unique numbering\nSELECT name, salary, dept_id,\n       ROW_NUMBER() OVER (ORDER BY salary DESC) AS overall_rank\nFROM employees;\n\n-- RANK within department\nSELECT name, salary, dept_id,\n       RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS dept_rank\nFROM employees;\n\n-- Running total\nSELECT order_date, amount,\n       SUM(amount) OVER (ORDER BY order_date) AS running_total\nFROM orders;\n\n-- LAG: compare with previous row\nSELECT month, revenue,\n       LAG(revenue, 1) OVER (ORDER BY month) AS prev_month,\n       ROUND((revenue - LAG(revenue, 1) OVER (ORDER BY month))\n             / LAG(revenue, 1) OVER (ORDER BY month) * 100, 2) AS growth_pct\nFROM monthly_revenue;\n\n-- Top 3 per department\nWITH ranked AS (\n    SELECT name, salary, dept_id,\n           DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk\n    FROM employees\n)\nSELECT * FROM ranked WHERE rnk <= 3;\n\n-- Moving average (3-month)\nSELECT month, revenue,\n       ROUND(AVG(revenue) OVER (\n           ORDER BY month\n           ROWS BETWEEN 2 PRECEDING AND CURRENT ROW\n       ), 2) AS moving_avg_3m\nFROM monthly_revenue;',
        "Write a query using window functions to find each employee's salary percentile within their department.",
        "Use PERCENT_RANK() OVER (PARTITION BY dept_id ORDER BY salary).", "",
        "fade-in", "advanced", 25)

    # ─── Module 6: Indexing & Optimization ───────────────────
    m = add_module(db, c.id, "Indexing & Performance", "indexing",
                   "Speed up queries with proper indexing", 5, "⚡")

    l = add_lesson(db, m.id, 0, "Indexes & Query Optimization", "indexes",
        """<h2>MySQL Indexes</h2>
<p>Indexes are data structures that speed up data retrieval at the cost of slower writes.</p>
<h3>Index Types</h3>
<table class='info-table'><tr><th>Type</th><th>Purpose</th><th>Example</th></tr>
<tr><td>PRIMARY</td><td>Unique identifier</td><td>Auto-created</td></tr>
<tr><td>UNIQUE</td><td>No duplicate values</td><td>Email column</td></tr>
<tr><td>INDEX</td><td>Speed up lookups</td><td>Frequently searched columns</td></tr>
<tr><td>FULLTEXT</td><td>Text search</td><td>Article content</td></tr>
<tr><td>COMPOSITE</td><td>Multi-column index</td><td>(last_name, first_name)</td></tr></table>
<h3>EXPLAIN — Query Analysis</h3>
<p>Use <code>EXPLAIN</code> before any SELECT to see how MySQL executes the query.</p>
<div class='concept-box'><h3>💡 Indexing Rules of Thumb</h3>
<ol><li>Index columns used in WHERE, JOIN, ORDER BY</li>
<li>Don't over-index (slows INSERT/UPDATE)</li>
<li>Composite index: put most selective column first</li>
<li>Indexes don't help if you SELECT * from entire table</li></ol></div>""",
        '-- Create indexes\nCREATE INDEX idx_name ON students(name);\nCREATE UNIQUE INDEX idx_email ON students(email);\nCREATE INDEX idx_dept_salary ON employees(dept_id, salary);\nCREATE FULLTEXT INDEX idx_content ON articles(title, body);\n\n-- Show indexes\nSHOW INDEX FROM students;\n\n-- Analyze a query with EXPLAIN\nEXPLAIN SELECT * FROM students WHERE name = "Alice";\n\nEXPLAIN SELECT e.name, d.name\nFROM employees e\nJOIN departments d ON e.dept_id = d.id\nWHERE e.salary > 80000;\n\n-- Full-text search\nSELECT title, body,\n       MATCH(title, body) AGAINST("MySQL indexing" IN NATURAL LANGUAGE MODE) AS relevance\nFROM articles\nWHERE MATCH(title, body) AGAINST("MySQL indexing")\nORDER BY relevance DESC;\n\n-- Drop index\nDROP INDEX idx_name ON students;\n\n-- Query optimization tips\n-- BAD: function on indexed column prevents index use\nSELECT * FROM students WHERE YEAR(enrolled_date) = 2024;\n-- GOOD: range query uses index\nSELECT * FROM students\nWHERE enrolled_date BETWEEN "2024-01-01" AND "2024-12-31";',
        "Create appropriate indexes for a query that searches orders by customer_id and date range.",
        "Use a composite index: CREATE INDEX idx_cust_date ON orders(customer_id, order_date);", "",
        "slide-up", "advanced", 20)
    add_quiz(db, l.id, "Indexing Quiz", [
        ("What does an index speed up?", "INSERT", "UPDATE", "SELECT/search", "DELETE", "c"),
        ("What does EXPLAIN do?", "Explains SQL syntax", "Shows query execution plan", "Runs the query", "Creates documentation", "b"),
        ("Which index type is for text search?", "UNIQUE", "COMPOSITE", "FULLTEXT", "BTREE", "c"),
    ])

    # ─── Module 7: Transactions & Admin ───────────────────
    m = add_module(db, c.id, "Transactions & Administration", "transactions",
                   "ACID properties, transactions, and database administration", 6, "🔒")

    l = add_lesson(db, m.id, 0, "Transactions & ACID", "transactions",
        """<h2>Database Transactions</h2>
<p>A transaction is a sequence of operations that must ALL succeed or ALL fail.</p>
<h3>ACID Properties</h3>
<table class='info-table'><tr><th>Property</th><th>Meaning</th><th>Example</th></tr>
<tr><td><strong>Atomicity</strong></td><td>All or nothing</td><td>Bank transfer: debit AND credit both succeed or both fail</td></tr>
<tr><td><strong>Consistency</strong></td><td>Valid state → valid state</td><td>Total money in system stays the same</td></tr>
<tr><td><strong>Isolation</strong></td><td>Concurrent transactions don't interfere</td><td>Two transfers don't corrupt each other</td></tr>
<tr><td><strong>Durability</strong></td><td>Committed = permanent</td><td>Data survives server crash</td></tr></table>
<div class='concept-box'><h3>💡 Real-World Example</h3>
<p>ATM withdrawal: (1) check balance, (2) debit account, (3) dispense cash. If step 3 fails, steps 1-2 must rollback!</p></div>""",
        '-- Start a transaction\nSTART TRANSACTION;\n\n-- Bank transfer: Alice sends $500 to Bob\nUPDATE accounts SET balance = balance - 500\nWHERE owner = "Alice" AND balance >= 500;\n\nUPDATE accounts SET balance = balance + 500\nWHERE owner = "Bob";\n\n-- Check if both succeeded\n-- If everything OK:\nCOMMIT;\n-- If something went wrong:\n-- ROLLBACK;\n\n-- Transaction with error handling (stored procedure)\nDELIMITER //\nCREATE PROCEDURE transfer_funds(\n    IN from_id INT,\n    IN to_id INT,\n    IN amount DECIMAL(10,2)\n)\nBEGIN\n    DECLARE EXIT HANDLER FOR SQLEXCEPTION\n    BEGIN\n        ROLLBACK;\n        SELECT "Transfer failed!" AS message;\n    END;\n\n    START TRANSACTION;\n\n    UPDATE accounts SET balance = balance - amount\n    WHERE id = from_id AND balance >= amount;\n\n    IF ROW_COUNT() = 0 THEN\n        SIGNAL SQLSTATE "45000"\n        SET MESSAGE_TEXT = "Insufficient funds";\n    END IF;\n\n    UPDATE accounts SET balance = balance + amount\n    WHERE id = to_id;\n\n    COMMIT;\n    SELECT "Transfer successful!" AS message;\nEND //\nDELIMITER ;\n\n-- Usage\nCALL transfer_funds(1, 2, 500.00);',
        "Write a transaction that places an order: insert into orders, update product stock, and handle errors.",
        "Use START TRANSACTION, INSERT, UPDATE, then COMMIT. Include balance/stock checks.", "",
        "fade-in", "advanced", 20)

    l = add_lesson(db, m.id, 1, "Views, Stored Procedures & Triggers", "views-procedures",
        """<h2>Database Objects</h2>
<h3>Views</h3>
<p>A saved SELECT query that acts like a virtual table. Simplifies complex queries.</p>
<h3>Stored Procedures</h3>
<p>Reusable SQL code blocks stored in the database. Like functions for SQL.</p>
<h3>Triggers</h3>
<p>Automatic actions that run BEFORE or AFTER INSERT/UPDATE/DELETE.</p>""",
        '-- VIEW: virtual table from a query\nCREATE VIEW employee_details AS\nSELECT e.id, e.name, d.name AS department,\n       e.salary, e.salary * 12 AS annual_salary\nFROM employees e\nJOIN departments d ON e.dept_id = d.id;\n\n-- Use view like a table\nSELECT * FROM employee_details\nWHERE annual_salary > 100000;\n\n-- STORED PROCEDURE: reusable SQL\nDELIMITER //\nCREATE PROCEDURE get_department_stats(IN dept_name VARCHAR(100))\nBEGIN\n    SELECT d.name AS department,\n           COUNT(e.id) AS employees,\n           ROUND(AVG(e.salary), 2) AS avg_salary,\n           SUM(e.salary) AS total_payroll\n    FROM departments d\n    LEFT JOIN employees e ON d.id = e.dept_id\n    WHERE d.name = dept_name\n    GROUP BY d.name;\nEND //\nDELIMITER ;\n\nCALL get_department_stats("Engineering");\n\n-- TRIGGER: auto-action on data change\nCREATE TRIGGER before_employee_insert\nBEFORE INSERT ON employees\nFOR EACH ROW\nBEGIN\n    SET NEW.name = TRIM(NEW.name);\n    SET NEW.email = LOWER(NEW.email);\nEND;\n\n-- Audit trigger\nCREATE TABLE salary_audit (\n    id INT AUTO_INCREMENT PRIMARY KEY,\n    employee_id INT, old_salary DECIMAL(10,2),\n    new_salary DECIMAL(10,2), changed_at TIMESTAMP DEFAULT NOW()\n);\n\nCREATE TRIGGER after_salary_update\nAFTER UPDATE ON employees\nFOR EACH ROW\nBEGIN\n    IF OLD.salary != NEW.salary THEN\n        INSERT INTO salary_audit (employee_id, old_salary, new_salary)\n        VALUES (OLD.id, OLD.salary, NEW.salary);\n    END IF;\nEND;',
        "Create a view for student grades and a stored procedure that returns GPA for a given student.",
        "The view joins students and grades tables. The procedure takes student_id as INPUT parameter.", "",
        "scale-in", "advanced", 20)

    return c
