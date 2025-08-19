# Learning Log

A web application that allows users to log information they've learned about particular topics.

![Learning Log Screenshot](docs/images/Learning_log-1.PNG)

## About

This project is based on the "Learning Log" project from Eric Matthes' book "Python Crash Course" (2nd Edition). It's a Django-based web application that allows users to:

- Create an account and log in
- Create topics of interest
- Add entries to topics
- Edit and delete entries
- Delete topics

## Screenshots

### Topics Page
![Topics Page](docs/images/Learning_log-2.PNG)

### Entries Page
![Entries Page](docs/images/Learning_log-3.PNG)

## Customizations

This version includes several customizations beyond the original book project:

- Enhanced UI with Bootstrap 5 styling
- Delete functionality for both topics and entries
- Confirmation dialogs to prevent accidental deletions
- Responsive design for various screen sizes
- Improved form styling

## Technologies Used

- Python 3
- Django
- Bootstrap 5
- SQLite database

## Getting Started

1. Clone this repository
2. Create a virtual environment: `python -m venv ll_env`
3. Activate the virtual environment:
   - Windows: `ll_env\Scripts\activate`
   - macOS/Linux: `source ll_env/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Start the development server: `python manage.py runserver`
7. Visit `http://localhost:8000` in your browser

## Credits

- Original project concept and code from "Python Crash Course" by Eric Matthes
- Bootstrap 5 styling is a bit different than in book. Delete functionality added as custom enhancements

## License

This project is intended for educational purposes. The original concept belongs to Eric Matthes and No Starch Press.
