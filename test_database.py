
from database.connection import Base, engine, SessionLocal
from database.models import Prediction

# Ensure table exists
Base.metadata.create_all(bind=engine)

# Create a database session
db = SessionLocal()

try:
    # Insert a test prediction
    new_prediction = Prediction(
        input_data={"area": 80, "bedrooms": 2},
        prediction=1250.50,
    )

    db.add(new_prediction)
    db.commit()
    db.refresh(new_prediction)

    print("Prediction inserted successfully!")
    print("ID:", new_prediction.id)
    print("Prediction:", new_prediction.prediction)

    # Retrieve predictions
    predictions = db.query(Prediction).all()

    print("\nPast predictions:")
    for item in predictions:
        print(
            item.id,
            item.input_data,
            item.prediction,
            item.created_at,
        )

finally:
    db.close()
