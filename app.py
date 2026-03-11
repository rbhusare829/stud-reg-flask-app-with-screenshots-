from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# =============================================
# DATABASE CONFIGURATION - Change as per yours
# =============================================
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',   # <-- apla MySQL password yete
    'database': 'student_db'
}

def get_db_connection():
    """Database connection banayta"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        print(f"Database Error: {e}")
        return None

def init_db():
    """Database aani table create karta - pehli baar chalvaycha"""
    try:
        # Pehle database banava (without database name)
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS student_db")
        cursor.execute("USE student_db")
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) NOT NULL UNIQUE,
                phone VARCHAR(15) NOT NULL,
                course VARCHAR(100) NOT NULL,
                address TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
        cursor.close()
        conn.close()
        print("✅ Database aani Table tayar!")
    except Error as e:
        print(f"❌ DB Init Error: {e}")

# =============================================
# ROUTES
# =============================================

@app.route('/')
def index():
    """Home page - Registration Form"""
    return render_template('index.html')


@app.route('/register', methods=['POST'])
def register():
    """Student data save karto"""
    # Form madhun data gheto
    name    = request.form.get('name', '').strip()
    email   = request.form.get('email', '').strip()
    phone   = request.form.get('phone', '').strip()
    course  = request.form.get('course', '').strip()
    address = request.form.get('address', '').strip()

    # Server-side validation
    errors = []
    if not name:
        errors.append("Name required aahe.")
    if not email or '@' not in email:
        errors.append("Valid Email required aahe.")
    if not phone or not phone.isdigit() or len(phone) < 10:
        errors.append("Valid 10-digit Phone Number required aahe.")
    if not course:
        errors.append("Course select kara.")
    if not address:
        errors.append("Address required aahe.")

    if errors:
        for err in errors:
            flash(err, 'danger')
        return redirect(url_for('index'))

    # Database madhe save karto
    conn = get_db_connection()
    if conn is None:
        flash("❌ Database connect hovat nahi. Check kara.", 'danger')
        return redirect(url_for('index'))

    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO students (name, email, phone, course, address) VALUES (%s, %s, %s, %s, %s)",
            (name, email, phone, course, address)
        )
        conn.commit()
        flash(f"✅ {name} cha registration successful!", 'success')
    except mysql.connector.IntegrityError:
        flash("❌ Ha email already registered aahe!", 'danger')
    except Error as e:
        flash(f"❌ Error: {e}", 'danger')
    finally:
        cursor.close()
        conn.close()

    return redirect(url_for('index'))


@app.route('/students')
def students():
    """Sagle registered students dakhavto"""
    conn = get_db_connection()
    if conn is None:
        flash("❌ Database connect hovat nahi.", 'danger')
        return render_template('students.html', students=[])

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students ORDER BY created_at DESC")
        all_students = cursor.fetchall()
    except Error as e:
        flash(f"❌ Error: {e}", 'danger')
        all_students = []
    finally:
        cursor.close()
        conn.close()

    return render_template('students.html', students=all_students)


@app.route('/edit/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    """Student record edit karto"""
    conn = get_db_connection()
    if conn is None:
        flash("❌ Database connect hovat nahi.", 'danger')
        return redirect(url_for('students'))

    if request.method == 'POST':
        name    = request.form.get('name', '').strip()
        email   = request.form.get('email', '').strip()
        phone   = request.form.get('phone', '').strip()
        course  = request.form.get('course', '').strip()
        address = request.form.get('address', '').strip()

        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE students SET name=%s, email=%s, phone=%s, course=%s, address=%s WHERE id=%s",
                (name, email, phone, course, address, student_id)
            )
            conn.commit()
            flash("✅ Record updated successfully!", 'success')
        except Error as e:
            flash(f"❌ Error: {e}", 'danger')
        finally:
            cursor.close()
            conn.close()
        return redirect(url_for('students'))

    # GET - student data fetch karto edit form sathi
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM students WHERE id=%s", (student_id,))
        student = cursor.fetchone()
    except Error as e:
        student = None
    finally:
        cursor.close()
        conn.close()

    if not student:
        flash("Student sapadla nahi!", 'danger')
        return redirect(url_for('students'))

    return render_template('edit.html', student=student)


@app.route('/delete/<int:student_id>')
def delete_student(student_id):
    """Student record delete karto"""
    conn = get_db_connection()
    if conn is None:
        flash("❌ Database connect hovat nahi.", 'danger')
        return redirect(url_for('students'))

    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE id=%s", (student_id,))
        conn.commit()
        flash("🗑️ Student record deleted!", 'warning')
    except Error as e:
        flash(f"❌ Error: {e}", 'danger')
    finally:
        cursor.close()
        conn.close()

    return redirect(url_for('students'))


# =============================================
# MAIN
# =============================================
if __name__ == '__main__':
    init_db()   # Database + Table create karto
    app.run(debug=True, host='0.0.0.0', port=5000)
