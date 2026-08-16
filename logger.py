from database import db

def log_activity(user, aktivitas):
    cursor = db.cursor()
    
    cursor.execute(
        """
        INSERT INTO logs (user, aktivitas)
        VALUES (%s, %s)
        """,
        (user, aktivitas)
    )
        
    db.commit()
    cursor.close()