try:
    from flask import Flask
    from flask_sqlalchemy import SQLAlchemy
    print("Imports successful")
except ImportError as e:
    print(f"Import error: {e}")