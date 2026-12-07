import os


class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "amazon_clone_secret_key_2026"
    )

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "mysql+pymysql://root:123456@localhost/amazon"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False