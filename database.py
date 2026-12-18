
import duckdb

# Database bağlantısı
conn = duckdb.connect("database.duckdb")

# Tələbələr cədvəli
conn.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY,
    name VARCHAR,
    age INTEGER,
    email VARCHAR
)
""")

# Kurslar cədvəli
conn.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY,
    title VARCHAR,
    price DOUBLE
)
""")

# Tələbə məlumatları
conn.execute("""
INSERT INTO students VALUES
(1, 'Ali', 21, 'ali@gmail.com'),
(2, 'Aysel', 22, 'aysel@gmail.com'),
(3, 'Murad', 23, 'murad@gmail.com')
ON CONFLICT (id) DO NOTHING
""")

# Kurs məlumatları
conn.execute("""
INSERT INTO courses VALUES
(1, 'Python', 150),
(2, 'Data Analytics', 200),
(3, 'SQL', 100)
ON CONFLICT (id) DO NOTHING
""")

# Nəticələrin göstərilməsi
print("TƏLƏBƏLƏR:")
print(conn.execute("SELECT * FROM students").fetchdf())

print("\nKURSLAR:")
print(conn.execute("SELECT * FROM courses").fetchdf())

print("\nDATABASE UĞURLA YARADILDI!")

conn.close()
