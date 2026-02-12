import sqlite3
import os

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# Tabloları oluştur
cursor.execute("PRAGMA foreign_keys = ON;")

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course TEXT,
    grade REAL,
    FOREIGN KEY(student_id) REFERENCES students(id)
)
""")
conn.commit()

def add_student():
    name = input("Öğrenci adı: ")
    age = int(input("Yaş: "))
    cursor.execute("INSERT INTO students (name, age) VALUES (?, ?)", (name, age))
    conn.commit()
    # EKLENEN ÖĞRENCİNİN ID'SİNİ GÖSTERELİM
    print(f"✅ Öğrenci eklendi! -> Atanan ID: {cursor.lastrowid}")
    print("(Not eklerken bu ID numarasını kullanmalısın!)")

def add_grade():
    try:
        s_id = input("Öğrenci ID: ")
        if not s_id.isdigit():
            print("❌ Hata: ID bir sayı olmalıdır.")
            return
        student_id = int(s_id)
        
        course = input("Ders adı: ")
        grade = float(input("Not: "))
        
        cursor.execute("INSERT INTO grades (student_id, course, grade) VALUES (?, ?, ?)", (student_id, course, grade))
        conn.commit()
        print("✅ Not başarıyla eklendi.")
    except Exception as e:
        print(f"❌ Bir hata oluştu: {e}")

def list_students_with_grades():
    # LEFT JOIN yapıyoruz: Notu olmayan öğrencileri de göstersin.
    cursor.execute("""
    SELECT students.id, students.name, grades.course, grades.grade
    FROM students
    LEFT JOIN grades ON students.id = grades.student_id
    """)
    rows = cursor.fetchall()
    
    if not rows:
        print("⚠️ Hiç kayıt bulunamadı.")
        return

    print("\n--- DETAYLI LİSTE ---")
    print(f"{'ID':<5} {'İsim':<15} {'Ders':<15} {'Not'}")
    print("-" * 45)
    
    for row in rows:
        st_id = row[0]
        name = row[1]
        course = row[2] if row[2] else "---" # Ders yoksa çizgi çek
        grade = row[3] if row[3] else "---"  # Not yoksa çizgi çek
        
        print(f"{st_id:<5} {name:<15} {course:<15} {grade}")

def show_average_by_student():
    cursor.execute("""
    SELECT students.name, AVG(grades.grade)
    FROM students
    JOIN grades ON students.id = grades.student_id
    GROUP BY students.name
    """)
    rows = cursor.fetchall()

    if not rows:
        print("⚠️ Not girişi yapılmış öğrenci yok.")
        return

    print("\n--- ORTALAMALAR ---")
    for row in rows:
        print(f"{row[0]} - Ortalama: {row[1]:.2f}")

while True:
    print("\n" + "="*30)
    print("1- Öğrenci Ekle")
    print("2- Not Ekle")
    print("3- Listele (Hepsi)")
    print("4- Ortalamalar")
    print("5- Çıkış")
    choice = input("Seçiminiz: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        add_grade()
    elif choice == "3":
        list_students_with_grades()
    elif choice == "4":
        show_average_by_student()
    elif choice == "5":
        print("Çıkılıyor...")
        break
    else:
        print("Geçersiz seçim.")

conn.close()