class Config():
    DEBUG= False
    SQLALCHEMY_TRACK_MODIFICATIONS = True

class LocalDevelopmentConfig(Config):
    # config
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///parking.db"

    # config for security
    SECRET_KEY = "your_secret_key"
    SECURITY_PASSWORD_HASH = "bcrypt"
    SECURITY_PASSWORD_SALT = "your_secret_key_salt"
    WFT_CSRF_ENABLED = False
    SECURITY_TOKEN_AUTHENTICATION_HEADER = "Authorization-Token"