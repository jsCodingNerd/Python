from flask import Flask, render_template, request, redirect
import sqlite3
import google.generativeai as genai 
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")
def get_recommendations(book_name):
    prompt = f"Suggest 5 books similar to '{book_name}' with short reasons."

    response = model.generate_content(prompt)
    return response.text

app = Flask(__name__)
@app.route('/')
def home():
    search = request.args.get('search', '')
    status = request.args.get('status','all')
    conn = sqlite3.connect('database.db')
    query = 'SELECT * FROM books WHERE 1=1'
    params = []
    if search:
        query+=" AND (title LIKE? OR author LIKE?)"
        params.append(f"%{search}%")
        params.append(f"%{search}%")
    if status!='all':
        query+=" AND status = ?"
        params.append(status)

    books = conn.execute(query,params).fetchall()
    conn.close()
    return render_template('index.html', books=books, search=search, status=status)

#Adding books to it.
@app.route('/add',methods=['POST'])
def add_book():
    title = request.form['title']
    author = request.form['author']
    print("Received : ", title, author)
    conn = sqlite3.connect('database.db')
    conn.execute(
        'INSERT INTO books(title, author, status) VALUES (?,?,?)',
        (title, author, 'unread')
    )
    conn.commit()
    print("Inserted successfully!")

    books = conn.execute('SELECT * FROM books').fetchall()
    print("Books in DB:", books)
    conn.close()
    return redirect('/')

#Deleting the book
@app.route('/delete/<int:id>')
def delete_book(id):
    conn = sqlite3.connect('database.db')
    conn.execute('DELETE FROM books WHERE id = ?',(id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/toggle/<int:id>')
def toggle_status(id):

    conn = sqlite3.connect('database.db')
    book = conn.execute('SELECT status FROM books WHERE id = ?',(id,)).fetchone()
    new_status='read' if book[0] == 'unread' else 'unread'
    conn.execute('UPDATE books SET status = ? WHERE id = ?',(new_status, id))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route("/recommend", methods=["POST"])
def recommend():
    book = request.form["book"]

    try:
        result = get_recommendations(book)
        recommendations = []
        lines = result.split("\n")
        current_title = None
        for line in lines:
            line = line.strip()

            #detect numbered list
            if line and line[0].isdigit() and '.' in line:
                title_part = line.split('.', 1)[1].strip()
                recommendations.append({"title": title_part, "reason": ""})
            elif line.startswith("Reason:") and recommendations:
                reason_part = line.split(':', 1)[1].strip()
                recommendations[-1]["reason"] = reason_part
        return render_template("index.html", recommendations=recommendations)

    except Exception as e:
        return f"ERROR: {e}"
    

if __name__=='__main__':
    app.run(host="0.0.0.0", port=5000)


