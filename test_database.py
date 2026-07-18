from app.database.database import engine

try:
    with engine.connect():
        print("Database Connected successfully!")

except Exception as error:
    print("Connection Failed.")
    print(error)
    