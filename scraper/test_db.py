from database import engine

try:

    with engine.connect() as conn:

        print("✅ Database Connected!")

except Exception as e:

    print(e)