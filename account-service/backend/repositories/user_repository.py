import sqlite3
from typing import Optional
from database import get_db_connection
from models.user_model import User
from datetime import datetime

class UserRepository:
    
    @staticmethod
    def create_user(name: str, username: str, password: str, gender: str, surname: Optional[str] = None) -> Optional[User]:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO users (name, surname, username, password, gender)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, surname, username, password, gender))
            
            user_id = cursor.lastrowid
            conn.commit()

            cursor.execute('SELECT * FROM users WHERE userid = ?', (user_id,))
            data = cursor.fetchone()
            
            if data:
                return User(
                    userid=data['userid'],
                    name=data['name'],
                    surname=data['surname'],
                    username=data['username'],
                    password=data['password'],
                    gender=data['gender'],
                    created_at=datetime.strptime(data['created_at'], '%Y-%m-%d %H:%M:%S') if data['created_at'] else None
                )
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
        
        return None
    

    @staticmethod
    def get_user_by_username(username: str) -> Optional[User]:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        data = cursor.fetchone()
        conn.close()
        
        if data:
            return User(
                userid=data['userid'],
                name=data['name'],
                surname=data['surname'],
                username=data['username'],
                password=data['password'],
                gender=data['gender'],
                created_at=datetime.strptime(data['created_at'], '%Y-%m-%d %H:%M:%S') if data['created_at'] else None
            )
        
        return None
    

    @staticmethod
    def get_user_by_id(userid: int) -> Optional[User]:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE userid = ?', (userid,))
        data = cursor.fetchone()
        conn.close()
        
        if data:
            return User(
                userid=data['userid'],
                name=data['name'],
                surname=data['surname'],
                username=data['username'],
                password=data['password'],
                gender=data['gender'],
                created_at=datetime.strptime(data['created_at'], '%Y-%m-%d %H:%M:%S') if data['created_at'] else None
            )
        
        return None
