from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuration de la base de données
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'  # SQLite pour simplicité
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modèle de base de données
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    year = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f'<Book {self.title}>'

# Créer la base de données si elle n'existe pas
with app.app_context():
    db.create_all()

# Routes CRUD

@app.route('/')
def index():
    # Lire tous les livres (Read)
    books = Book.query.all()  # Ici, Flask communique avec la DB via SQLAlchemy pour récupérer tous les enregistrements
    return render_template('index.html', books=books)

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        # Créer un nouveau livre (Create)
        title = request.form['title']
        author = request.form['author']
        year = int(request.form['year'])
        new_book = Book(title=title, author=author, year=year)
        db.session.add(new_book)  # Ajouter à la session
        db.session.commit()  # Commit pour sauvegarder dans la DB - Communication avec la DB
        return redirect(url_for('index'))
    return render_template('create.html')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    book = Book.query.get_or_404(id)  # Récupérer le livre par ID (Read)
    if request.method == 'POST':
        # Mettre à jour le livre (Update)
        book.title = request.form['title']
        book.author = request.form['author']
        book.year = int(request.form['year'])
        db.session.commit()  # Commit les changements - Communication avec la DB
        return redirect(url_for('index'))
    return render_template('create.html', book=book)

@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    book = Book.query.get_or_404(id)  # Récupérer le livre (Read)
    db.session.delete(book)  # Supprimer de la session
    db.session.commit()  # Commit la suppression - Communication avec la DB
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)