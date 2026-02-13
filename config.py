from sqlalchemy import create_engine


class Config(object):
    SECRET_KEY= "ClaveSecreta"
    SESSION_COOKIES_SECURE=False


class DevelopmentConfig(Config):
    DEBUG=True
    SQLALCHEMY_DATABASE_URI='mysql+pymsql://root:root@127.0.0.1/bdidgs803'
    SQLALCHEMY_TRACK_MODIFICSTIONS = False