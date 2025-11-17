from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
from sqlalchemy import func, text

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+mysqlconnector://root:February%401942@localhost/project'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = '20072532ea0db941538f7c253ee9182cc99d5a4909e182b9'
db = SQLAlchemy(app)

# Database Models
class Publisher(db.Model):
    __tablename__ = 'Publisher'
    PublisherID = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100))
    Address = db.Column(db.String(255))
    ContactEmail = db.Column(db.String(100))
    books = db.relationship('Book', backref='publisher', lazy=True)

class Author(db.Model):
    __tablename__ = 'Author'
    AuthorID = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100))
    Nationality = db.Column(db.String(50))
    BirthYear = db.Column(db.String(4))
    Biography = db.Column(db.Text)

class Genre(db.Model):
    __tablename__ = 'Genre'
    GenreID = db.Column(db.Integer, primary_key=True)
    GenreName = db.Column(db.String(50))

class Book(db.Model):
    __tablename__ = 'Book'
    BookID = db.Column(db.Integer, primary_key=True)
    Title = db.Column(db.String(255))
    ISBN = db.Column(db.String(20), unique=True)
    PublicationYear = db.Column(db.String(4))
    Edition = db.Column(db.String(50))
    Category = db.Column(db.String(50))
    ShelfLocation = db.Column(db.String(50))
    State = db.Column(db.Enum('Available', 'Checked Out', 'Lost'))
    PublisherID = db.Column(db.Integer, db.ForeignKey('Publisher.PublisherID'))
    authors = db.relationship('Author', secondary='BookAuthor', backref='books')
    genres = db.relationship('Genre', secondary='BookGenre', backref='books')

class BookAuthor(db.Model):
    __tablename__ = 'BookAuthor'
    BookID = db.Column(db.Integer, db.ForeignKey('Book.BookID'), primary_key=True)
    AuthorID = db.Column(db.Integer, db.ForeignKey('Author.AuthorID'), primary_key=True)

class BookGenre(db.Model):
    __tablename__ = 'BookGenre'
    BookID = db.Column(db.Integer, db.ForeignKey('Book.BookID'), primary_key=True)
    GenreID = db.Column(db.Integer, db.ForeignKey('Genre.GenreID'), primary_key=True)

class Member(db.Model):
    __tablename__ = 'Member'
    MemberID = db.Column(db.Integer, primary_key=True)
    Name = db.Column(db.String(100))
    Email = db.Column(db.String(100))
    Phone = db.Column(db.String(20))
    Address = db.Column(db.String(255))
    MembershipDate = db.Column(db.Date)
    MembershipType = db.Column(db.Enum('Student', 'Adult', 'Premium'))
    BorrowLimit = db.Column(db.Integer)
    loans = db.relationship('Loan', backref='member', lazy=True)

class Loan(db.Model):
    __tablename__ = 'Loan'
    LoanID = db.Column(db.Integer, primary_key=True)
    BookID = db.Column(db.Integer, db.ForeignKey('Book.BookID'))
    MemberID = db.Column(db.Integer, db.ForeignKey('Member.MemberID'))
    CheckoutDate = db.Column(db.Date)
    DueDate = db.Column(db.Date)
    ReturnDate = db.Column(db.Date)
    FineAmount = db.Column(db.Numeric(6,2))
    book = db.relationship('Book', backref='loans')
    fines = db.relationship('Fine', backref='loan', lazy=True)

class BookCopy(db.Model):
    __tablename__ = 'BookCopy'
    CopyID = db.Column(db.Integer, primary_key=True)
    BookID = db.Column(db.Integer, db.ForeignKey('Book.BookID'))
    State = db.Column(db.Enum('Available', 'Lost', 'Damaged'))
    AcquisitionDate = db.Column(db.Date)
    book = db.relationship('Book', backref='copies')

class Reservation(db.Model):
    __tablename__ = 'Reservation'
    ReservationID = db.Column(db.Integer, primary_key=True)
    BookID = db.Column(db.Integer, db.ForeignKey('Book.BookID'))
    MemberID = db.Column(db.Integer, db.ForeignKey('Member.MemberID'))
    ReservationDate = db.Column(db.Date)
    ExpiryDate = db.Column(db.Date)
    book = db.relationship('Book', backref='reservations')
    member = db.relationship('Member', backref='reservations')

class Fine(db.Model):
    __tablename__ = 'Fine'
    FineID = db.Column(db.Integer, primary_key=True)
    LoanID = db.Column(db.Integer, db.ForeignKey('Loan.LoanID'))
    Amount = db.Column(db.Numeric(6,2))
    IssueDate = db.Column(db.Date)
    PaymentStatus = db.Column(db.Enum('Paid', 'Unpaid'))

def initialize_database():
    with app.app_context():
        # Drop all existing tables
        db.drop_all()
        
        # Create all tables
        db.create_all()
        
        # Insert sample data
        insert_sample_data()

def insert_sample_data():
    # Add Publishers
    pub1 = Publisher(Name='Pearson', Address='123 Book St, NY', ContactEmail='contact@pearson.com')
    pub2 = Publisher(Name='McGraw Hill', Address='456 Learning Ave, CA', ContactEmail='info@mcgrawhill.com')
    db.session.add_all([pub1, pub2])
    db.session.commit()

    # Add Books
    book1 = Book(
        Title='Introduction to Java',
        ISBN='9780135166307',
        PublicationYear='2021',
        Edition='3rd',
        Category='Technology',
        ShelfLocation='A1',
        State='Available',
        PublisherID=1
    )
    book2 = Book(
        Title='Database Systems',
        ISBN='9781260799347',
        PublicationYear='2022',
        Edition='2nd',
        Category='Education',
        ShelfLocation='B2',
        State='Available',
        PublisherID=2
    )
    db.session.add_all([book1, book2])
    db.session.commit()

    # Add Authors
    author1 = Author(Name='John Doe', Nationality='USA', BirthYear='1980', Biography='Java expert')
    author2 = Author(Name='Jane Smith', Nationality='Canada', BirthYear='1975', Biography='Database specialist')
    db.session.add_all([author1, author2])
    db.session.commit()

    # Add Book-Author relationships
    db.session.execute(text("INSERT INTO BookAuthor (BookID, AuthorID) VALUES (1, 1), (2, 2)"))
    
    # Add Genres
    genre1 = Genre(GenreName='Technology')
    genre2 = Genre(GenreName='Education')
    db.session.add_all([genre1, genre2])
    db.session.commit()
    
    # Add Book-Genre relationships
    db.session.execute(text("INSERT INTO BookGenre (BookID, GenreID) VALUES (1, 1), (2, 2)"))
    
    # Add Members
    member1 = Member(
        Name='Alice Johnson',
        Email='alice@example.com',
        Phone='1234567890',
        Address='789 Library Rd',
        MembershipDate=datetime.strptime('2024-01-01', '%Y-%m-%d').date(),
        MembershipType='Student',
        BorrowLimit=3
    )
    member2 = Member(
        Name='Bob Williams',
        Email='bob@example.com',
        Phone='0987654321',
        Address='456 Reader Ln',
        MembershipDate=datetime.strptime('2023-06-15', '%Y-%m-%d').date(),
        MembershipType='Adult',
        BorrowLimit=5
    )
    db.session.add_all([member1, member2])
    db.session.commit()
    
    # Add Loans
    loan1 = Loan(
        BookID=1,
        MemberID=1,
        CheckoutDate=datetime.strptime('2024-03-01', '%Y-%m-%d').date(),
        DueDate=datetime.strptime('2024-03-15', '%Y-%m-%d').date(),
        ReturnDate=None,
        FineAmount=0.00
    )
    loan2 = Loan(
        BookID=2,
        MemberID=2,
        CheckoutDate=datetime.strptime('2024-03-05', '%Y-%m-%d').date(),
        DueDate=datetime.strptime('2024-03-20', '%Y-%m-%d').date(),
        ReturnDate=datetime.strptime('2024-03-18', '%Y-%m-%d').date(),
        FineAmount=0.00
    )
    db.session.add_all([loan1, loan2])
    db.session.commit()
    
    # Add Book Copies
    copy1 = BookCopy(
        BookID=1,
        State='Available',
        AcquisitionDate=datetime.strptime('2023-01-01', '%Y-%m-%d').date()
    )
    copy2 = BookCopy(
        BookID=2,
        State='Available',
        AcquisitionDate=datetime.strptime('2023-06-15', '%Y-%m-%d').date()
    )
    db.session.add_all([copy1, copy2])
    db.session.commit()
    
    # Add Reservation
    reservation1 = Reservation(
        BookID=1,
        MemberID=2,
        ReservationDate=datetime.strptime('2024-04-10', '%Y-%m-%d').date(),
        ExpiryDate=datetime.strptime('2024-04-13', '%Y-%m-%d').date()
    )
    db.session.add(reservation1)
    db.session.commit()
    
    # Add Fine
    fine1 = Fine(
        LoanID=1,
        Amount=5.00,
        IssueDate=datetime.strptime('2024-03-20', '%Y-%m-%d').date(),
        PaymentStatus='Unpaid'
    )
    db.session.add(fine1)
    db.session.commit()

# Routes
@app.route('/')
def home():
    stats = {
        'total_books': Book.query.count(),
        'available_books': Book.query.filter_by(State='Available').count(),
        'total_members': Member.query.count(),
        'active_loans': Loan.query.filter_by(ReturnDate=None).count(),
        'overdue_loans': Loan.query.filter(
            Loan.ReturnDate == None,
            Loan.DueDate < datetime.now().date()
        ).count(),
        'unpaid_fines': Fine.query.filter_by(PaymentStatus='Unpaid').count()
    }
    return render_template('dashboard.html', stats=stats)


@app.route('/books')
def books():
    books = Book.query.options(
        db.joinedload(Book.authors),
        db.joinedload(Book.genres)
    ).all()
    members = Member.query.all()  # Preserve checkout functionality
    return render_template('books.html', books=books, members=members)

@app.route('/book/<int:book_id>')
def book_details(book_id):
    book = Book.query.options(
        db.joinedload(Book.authors),
        db.joinedload(Book.genres),
        db.joinedload(Book.copies)
    ).get_or_404(book_id)
    return render_template('book_details.html', book=book)

@app.route('/edit_book/<int:book_id>', methods=['GET', 'POST'])
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)
    publishers = Publisher.query.all()  # Moved outside the POST check
    
    if request.method == 'POST':
        try:
            # Verify the form data is present
            if not all(field in request.form for field in ['title', 'isbn', 'year', 'edition', 
                                                         'category', 'location', 'state', 'publisher_id']):
                flash('Missing required form data', 'error')
                return render_template('edit_book.html', book=book, publishers=publishers)
            
            # Update book fields
            book.Title = request.form.get('title')
            book.ISBN = request.form.get('isbn')
            book.PublicationYear = request.form.get('year')
            book.Edition = request.form.get('edition')
            book.Category = request.form.get('category')
            book.ShelfLocation = request.form.get('location')
            book.State = request.form.get('state')
            book.PublisherID = request.form.get('publisher_id')
            
            db.session.commit()
            flash('Book updated successfully!', 'success')
            return redirect(url_for('book_details', book_id=book_id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating book: {str(e)}', 'error')
            return render_template('edit_book.html', book=book, publishers=publishers)
    
    return render_template('edit_book.html', book=book, publishers=publishers)

@app.route('/delete_book/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    try:
        db.session.delete(book)
        db.session.commit()
        flash('Book deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting book: {str(e)}', 'error')
    return redirect(url_for('books'))

@app.route('/members')
def members():
    members = Member.query.options(
        db.joinedload(Member.loans)  # Load loans efficiently
    ).all()
    return render_template('members.html', members=members)

@app.route('/member/<int:member_id>')
def member_details(member_id):
    member = Member.query.options(
        db.joinedload(Member.loans),
        db.joinedload(Member.reservations)
    ).get_or_404(member_id)
    
    current_loans = Loan.query.filter_by(
        MemberID=member_id,
        ReturnDate=None
    ).options(
        db.joinedload(Loan.book)
    ).all()
    return render_template('member_details.html', 
                         member=member, 
                         current_loans=current_loans)

@app.route('/edit_member/<int:member_id>', methods=['GET', 'POST'])
def edit_member(member_id):
    member = Member.query.get_or_404(member_id)
    if request.method == 'POST':
        try:
            member.Name = request.form['name']
            member.Email = request.form['email']
            member.Phone = request.form['phone']
            member.Address = request.form['address']
            member.MembershipType = request.form['type']
            member.BorrowLimit = request.form['limit']
            
            db.session.commit()
            flash('Member updated successfully!', 'success')
            return redirect(url_for('member_details', member_id=member_id))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating member: {str(e)}', 'error')
    return render_template('edit_member.html', member=member)

@app.route('/loans')
def loans():
    loans = Loan.query.options(
        db.joinedload(Loan.book),
        db.joinedload(Loan.member),
        db.joinedload(Loan.fines)
    ).order_by(Loan.DueDate.asc()).all()  # Sort by due date
    return render_template('loans.html', loans=loans)

@app.route('/pay_fine/<int:fine_id>', methods=['POST'])
def pay_fine(fine_id):
    fine = Fine.query.get_or_404(fine_id)
    try:
        fine.PaymentStatus = 'Paid'
        db.session.commit()
        flash('Fine paid successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error paying fine: {str(e)}', 'error')
    return redirect(url_for('loans'))

@app.route('/reservations')
def reservations():
    reservations = Reservation.query.options(
        db.joinedload(Reservation.book),
        db.joinedload(Reservation.member)
    ).filter(Reservation.ExpiryDate >= datetime.now().date()).all()
    return render_template('reservations.html', reservations=reservations)

@app.route('/cancel_reservation/<int:reservation_id>', methods=['POST'])
def cancel_reservation(reservation_id):
    reservation = Reservation.query.get_or_404(reservation_id)
    try:
        db.session.delete(reservation)
        db.session.commit()
        flash('Reservation cancelled successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error cancelling reservation: {str(e)}', 'error')
    return redirect(url_for('reservations'))

@app.route('/reports/overdue')
def overdue_report():
    overdue_loans = Loan.query.options(
        db.joinedload(Loan.book),
        db.joinedload(Loan.member)
    ).filter(
        Loan.ReturnDate == None,
        Loan.DueDate < datetime.now().date()
    ).order_by(Loan.DueDate.asc()).all()
    return render_template('overdue_report.html', loans=overdue_loans)

@app.route('/reports/popular_books')
def popular_books_report():
    popular_books = db.session.query(
        Book,
        func.count(Loan.LoanID).label('loan_count')
    ).join(Loan).group_by(Book.BookID).order_by(
        func.count(Loan.LoanID).desc()
    ).limit(10).all()
    return render_template('popular_books.html', books=popular_books)

@app.route('/search', methods=['GET', 'POST'])
def search():
    if request.method == 'POST':
        query = request.form.get('query')
        results = Book.query.filter(Book.Title.ilike(f'%{query}%')).all()
        return render_template('search.html', results=results, query=query)
    return render_template('search.html')

@app.route('/search_members', methods=['GET', 'POST'])
def search_members():
    if request.method == 'POST':
        query = request.form.get('query')
        members = Member.query.filter(
            Member.Name.ilike(f'%{query}%') | 
            Member.Email.ilike(f'%{query}%') |
            Member.Phone.ilike(f'%{query}%')
        ).all()
        return render_template('search_members.html', members=members, query=query)
    return render_template('search_members.html')

@app.route('/checkout', methods=['POST'])
def checkout():
    book_id = request.form.get('book_id')
    member_id = request.form.get('member_id')
    
    book = Book.query.get(book_id)
    if book and book.State == 'Available':
        book.State = 'Checked Out'
        new_loan = Loan(
            BookID=book_id,
            MemberID=member_id,
            CheckoutDate=datetime.now().date(),
            DueDate=datetime.now().date() + timedelta(days=14),
            ReturnDate=None,
            FineAmount=0.00
        )
        db.session.add(new_loan)
        db.session.commit()
        return redirect(url_for('loans'))
    return redirect(url_for('books'))

# Add to your routes in app.py
@app.route('/return_book/<int:loan_id>', methods=['POST'])
def return_book(loan_id):
    loan = Loan.query.get_or_404(loan_id)
    book = Book.query.get(loan.BookID)
    
    if book:
        book.State = 'Available'
        loan.ReturnDate = datetime.now().date()
        
        # Calculate fine if overdue
        if loan.ReturnDate > loan.DueDate:
            days_overdue = (loan.ReturnDate - loan.DueDate).days
            fine_amount = days_overdue * 1.00  # $1 per day late
            loan.FineAmount = fine_amount
            
            # Create fine record
            new_fine = Fine(
                LoanID=loan.LoanID,
                Amount=fine_amount,
                IssueDate=datetime.now().date(),
                PaymentStatus='Unpaid'
            )
            db.session.add(new_fine)
        
        db.session.commit()
        flash('Book returned successfully!', 'success')
    else:
        flash('Book not found!', 'error')
    return redirect(url_for('loans'))

# Add new route
@app.route('/genres')
def genres():
    # Get count of books per genre
    genre_stats = db.session.query(
        Genre.GenreName,
        db.func.count(BookGenre.BookID).label('book_count')
    ).join(BookGenre).group_by(Genre.GenreName).all()
    
    return render_template('genres.html', genre_stats=genre_stats)

@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        try:
            new_book = Book(
                Title=request.form['title'],
                ISBN=request.form['isbn'],
                PublicationYear=request.form['year'],
                Edition=request.form['edition'],
                Category=request.form['category'],
                ShelfLocation=request.form['location'],
                State='Available',
                PublisherID=request.form['publisher_id']
            )
            db.session.add(new_book)
            db.session.commit()
            flash('Book added successfully!', 'success')
            return redirect(url_for('books'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding book: {str(e)}', 'error')
    
    publishers = Publisher.query.all()
    return render_template('add_book.html', publishers=publishers)

@app.route('/add_member', methods=['GET', 'POST'])
def add_member():
    if request.method == 'POST':
        try:
            new_member = Member(
                Name=request.form['name'],
                Email=request.form['email'],
                Phone=request.form['phone'],
                Address=request.form['address'],
                MembershipDate=datetime.now().date(),
                MembershipType=request.form['type'],
                BorrowLimit=request.form['limit']
            )
            db.session.add(new_member)
            db.session.commit()
            flash('Member added successfully!', 'success')
            return redirect(url_for('members'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding member: {str(e)}', 'error')
    return render_template('add_member.html')


if __name__ == '__main__':
    # Initialize the database (only run once!)
    # initialize_database()
    
    # After first run, comment out the line above
    app.run(debug=True)