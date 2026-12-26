"""
=============================================================================
  CBSE CLASS 12 INFORMATICS PRACTICES (SUBJECT CODE: 065) PROJECT
  PROJECT TITLE: NUTRITION TRACKER & DIET ANALYSIS SYSTEM
  TEXTBOOK REFERENCE: SUMITA ARORA / NCERT INFORMATICS PRACTICES
  CONCEPTS USED:
    - Class 11 IP: Basic Python, Data Types, If-Elif-Else, For Loops, Functions
    - Class 12 IP Unit 1: Data Handling using Pandas (Series, DataFrames, Stats)
    - Class 12 IP Unit 1: Reading and Writing CSV files (read_csv, to_csv)
    - Class 12 IP Unit 1: Data Visualization using Pyplot (Bar, Barh, Line, Hist)
    - Class 12 IP Unit 2: Database Query using SQL (DDL, DML, GROUP BY, JOIN)
    - Class 12 IP Unit 3: Database Connectivity (mysql.connector, Cursor, Fetch)
    - GUI: Python standard Tkinter module (Simple procedural GUI)
=============================================================================
"""

import os
from datetime import date, timedelta
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tabulate import tabulate


# =====================================================================
# SECTION 1: FOOD DATASET (Preserved Default Database)
# =====================================================================
# Comprehensive Indian food composition dataset containing calories and macronutrients.
FOOD_DATA = [
    # Vegetables / Cooked Sabzis
    ("Aloo Sabzi", "Vegetables", "bowl", 150, 180, 3, 28, 6, 3, 3),
    ("Aloo Gobi", "Vegetables", "bowl", 150, 150, 4, 20, 6, 4, 3),
    ("Baingan Bharta", "Vegetables", "bowl", 150, 130, 3, 12, 8, 4, 4),
    ("Bhindi Masala", "Vegetables", "bowl", 150, 140, 3, 14, 8, 5, 3),
    ("Palak Sabzi", "Vegetables", "bowl", 150, 110, 4, 8, 7, 4, 2),
    ("Methi Sabzi", "Vegetables", "bowl", 150, 100, 4, 8, 6, 4, 1),
    ("Gobi Matar", "Vegetables", "bowl", 150, 140, 5, 15, 7, 4, 3),
    ("Mixed Vegetable Curry", "Vegetables", "bowl", 150, 150, 4, 17, 7, 4, 4),
    ("Karela Sabzi", "Vegetables", "bowl", 150, 110, 3, 10, 6, 4, 2),
    ("Tinda Sabzi", "Vegetables", "bowl", 150, 100, 2, 10, 5, 3, 3),
    ("Lauki Sabzi", "Vegetables", "bowl", 150, 90, 2, 10, 4, 2, 3),
    ("Parwal Sabzi", "Vegetables", "bowl", 150, 100, 2, 10, 5, 3, 3),
    ("Kaddu Sabzi", "Vegetables", "bowl", 150, 100, 2, 14, 4, 3, 5),
    ("Tori Sabzi", "Vegetables", "bowl", 150, 85, 2, 9, 4, 2, 3),
    ("Shimla Mirch Sabzi", "Vegetables", "bowl", 150, 110, 2, 10, 7, 3, 4),
    ("Gajar Matar", "Vegetables", "bowl", 150, 130, 4, 15, 6, 4, 6),
    ("Arbi Sabzi", "Vegetables", "bowl", 150, 160, 3, 22, 7, 4, 2),
    ("Cabbage Sabzi", "Vegetables", "bowl", 150, 100, 3, 10, 6, 3, 4),
    ("Chana Masala", "Vegetables", "bowl", 150, 210, 9, 28, 7, 7, 4),
    ("Rajma Curry", "Vegetables", "bowl", 150, 220, 10, 30, 6, 8, 3),
    ("Soyabean Curry", "Vegetables", "bowl", 150, 190, 15, 14, 9, 6, 3),
    ("Kadhi", "Vegetables", "bowl", 150, 150, 5, 12, 9, 1, 3),
    ("Sambhar", "Vegetables", "bowl", 150, 140, 6, 18, 5, 5, 3),
    ("Dum Aloo", "Vegetables", "bowl", 150, 220, 4, 25, 11, 3, 3),
    ("Jeera Aloo", "Vegetables", "bowl", 150, 170, 3, 25, 6, 3, 2),
    ("Chole", "Vegetables", "bowl", 150, 230, 9, 30, 8, 7, 5),
    ("Tomato (raw)", "Vegetables", "piece", 100, 18, 0.9, 3.9, 0.2, 1.2, 2.6),
    ("Onion (raw)", "Vegetables", "piece", 100, 40, 1.1, 9.3, 0.1, 1.7, 4.2),
    ("Cucumber (raw)", "Vegetables", "cup", 100, 15, 0.7, 3.6, 0.1, 0.5, 1.7),
    ("Carrot (raw)", "Vegetables", "piece", 60, 25, 0.6, 5.8, 0.1, 1.7, 2.9),
    ("Green Peas (boiled)", "Vegetables", "cup", 80, 67, 4.3, 12.5, 0.4, 3.6, 4.7),

    # Fruits
    ("Banana", "Fruits", "piece", 120, 105, 1.3, 27, 0.4, 3.1, 14),
    ("Apple", "Fruits", "piece", 150, 78, 0.4, 21, 0.3, 3.6, 15.6),
    ("Mango", "Fruits", "piece", 200, 120, 1.6, 30, 0.6, 3.2, 27),
    ("Papaya", "Fruits", "cup", 145, 62, 0.7, 16, 0.2, 2.5, 11),
    ("Guava", "Fruits", "piece", 100, 68, 2.6, 14, 1, 5.4, 8.9),
    ("Orange", "Fruits", "piece", 130, 62, 1.2, 15.4, 0.2, 3.1, 12),
    ("Watermelon", "Fruits", "cup", 150, 46, 0.9, 11.5, 0.2, 0.6, 9.4),
    ("Pomegranate", "Fruits", "cup", 174, 144, 2.9, 32.5, 2, 7, 24),
    ("Grapes", "Fruits", "cup", 150, 104, 1.1, 27, 0.2, 1.4, 23),
    ("Pineapple", "Fruits", "cup", 165, 82, 0.9, 21.6, 0.2, 2.3, 16),

    # Bread & Roti
    ("Chapati / Roti", "Bread & Roti", "piece", 30, 85, 2.7, 18, 0.4, 2.2, 0.4),
    ("Phulka", "Bread & Roti", "piece", 25, 70, 2.2, 15, 0.3, 1.8, 0.3),
    ("Tandoori Roti", "Bread & Roti", "piece", 60, 150, 5, 30, 1.5, 2.5, 0.5),
    ("Naan (plain)", "Bread & Roti", "piece", 90, 260, 8, 45, 6, 2, 2),
    ("Butter Naan", "Bread & Roti", "piece", 95, 310, 8, 45, 11, 2, 2),
    ("Aloo Paratha", "Bread & Roti", "piece", 100, 250, 6, 35, 10, 3, 2),
    ("Paneer Paratha", "Bread & Roti", "piece", 100, 280, 10, 30, 13, 2, 2),
    ("Plain Paratha", "Bread & Roti", "piece", 70, 210, 4, 26, 10, 2, 1),
    ("Puri", "Bread & Roti", "piece", 25, 100, 2, 12, 5, 1, 0.5),
    ("Bhatura", "Bread & Roti", "piece", 90, 300, 7, 40, 13, 2, 2),

    # Dal & Pulses
    ("Dal Tadka", "Dal & Pulses", "bowl", 150, 180, 9, 22, 6, 5, 2),
    ("Dal Fry", "Dal & Pulses", "bowl", 150, 200, 9, 24, 8, 5, 2),
    ("Dal Makhani", "Dal & Pulses", "bowl", 150, 280, 10, 26, 16, 6, 3),
    ("Moong Dal", "Dal & Pulses", "bowl", 150, 150, 9, 22, 3, 6, 2),
    ("Toor / Arhar Dal", "Dal & Pulses", "bowl", 150, 170, 9, 24, 4, 6, 2),
    ("Chana Dal (cooked)", "Dal & Pulses", "bowl", 150, 200, 11, 28, 4, 7, 2),

    # Rice Dishes
    ("Plain Rice (cooked)", "Rice Dishes", "bowl", 150, 195, 4, 43, 0.5, 0.6, 0.1),
    ("Jeera Rice", "Rice Dishes", "bowl", 150, 220, 4, 42, 5, 1, 0.2),
    ("Veg Pulao", "Rice Dishes", "bowl", 200, 280, 6, 48, 7, 3, 3),
    ("Veg Biryani", "Rice Dishes", "plate", 250, 380, 8, 58, 12, 4, 4),
    ("Curd Rice", "Rice Dishes", "bowl", 200, 240, 7, 38, 6, 1, 4),
    ("Khichdi", "Rice Dishes", "bowl", 200, 220, 8, 38, 5, 4, 2),

    # Paneer Dishes
    ("Paneer Curry", "Paneer Dishes", "bowl", 150, 280, 14, 10, 20, 2, 3),
    ("Matar Paneer", "Paneer Dishes", "bowl", 150, 260, 13, 14, 17, 3, 4),
    ("Palak Paneer", "Paneer Dishes", "bowl", 150, 270, 14, 10, 19, 4, 3),
    ("Shahi Paneer", "Paneer Dishes", "bowl", 150, 320, 13, 14, 24, 2, 5),
    ("Paneer Butter Masala", "Paneer Dishes", "bowl", 150, 330, 13, 16, 25, 2, 6),

    # Breakfast & Snacks
    ("Poha", "Breakfast", "bowl", 150, 250, 5, 42, 7, 3, 3),
    ("Upma", "Breakfast", "bowl", 150, 230, 6, 35, 7, 3, 2),
    ("Idli", "Breakfast", "piece", 35, 40, 1.5, 8, 0.2, 0.4, 0.1),
    ("Dosa (plain)", "Breakfast", "piece", 80, 130, 3, 20, 4, 1, 0.5),
    ("Masala Dosa", "Breakfast", "piece", 150, 250, 5, 35, 10, 2, 2),
    ("Samosa", "Snacks", "piece", 60, 260, 4, 28, 15, 2, 2),
    ("Kachori", "Snacks", "piece", 50, 220, 4, 22, 13, 2, 1),
    ("Dhokla", "Snacks", "plate", 100, 160, 6, 26, 3, 2, 4),

    # Dairy, Eggs, Non-Veg
    ("Milk (toned)", "Dairy", "glass", 200, 120, 6.6, 9.6, 4.8, 0, 9.6),
    ("Curd / Dahi", "Dairy", "bowl", 150, 100, 6, 7.5, 5, 0, 7.5),
    ("Paneer (raw)", "Dairy", "100g", 100, 265, 18, 1.2, 21, 0, 1.2),
    ("Boiled Egg", "Eggs", "piece", 50, 78, 6.3, 0.6, 5.3, 0, 0.6),
    ("Egg Bhurji", "Eggs", "bowl", 120, 190, 13, 4, 14, 1, 2),
    ("Chicken Curry", "Non-Veg", "bowl", 150, 280, 22, 8, 18, 1, 2),
    ("Tea (milk & sugar)", "Beverages", "cup", 150, 60, 1.5, 9, 2, 0, 8),
    ("Coffee (milk & sugar)", "Beverages", "cup", 150, 70, 2, 10, 2, 0, 8),
]


# =====================================================================
# SECTION 2: MYSQL DATABASE SETUP & OPERATIONS (Class 12 IP: Units 2 & 3)
# =====================================================================

def get_connection():
    """
    Connects to MySQL database server.
    Standard textbook syntax from Sumita Arora Chapter: MySQL Connectivity.
    """
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="nutrition_tracker"
        )
    except mysql.connector.Error:
        return mysql.connector.connect(
            host="localhost",
            user="nutrition_app",
            password="nutrition_pass",
            database="nutrition_tracker"
        )


def init_database():
    """
    Creates database and tables using standard DDL SQL queries.
    Populates default food items if empty.
    """
    try:
        con = mysql.connector.connect(host="localhost", user="root", password="")
    except mysql.connector.Error:
        try:
            con = mysql.connector.connect(host="localhost", user="nutrition_app", password="nutrition_pass")
        except mysql.connector.Error:
            pwd = simpledialog.askstring("MySQL Setup", "Enter MySQL root password (leave empty if none):", show="*") or ""
            con = mysql.connector.connect(host="localhost", user="root", password=pwd)

    cur = con.cursor()
    cur.execute("CREATE DATABASE IF NOT EXISTS nutrition_tracker")
    cur.execute("USE nutrition_tracker")

    # Table 1: user_profile
    cur.execute("""
        CREATE TABLE IF NOT EXISTS user_profile (
            user_id INT AUTO_INCREMENT PRIMARY KEY,
            age INT NOT NULL,
            height_cm DECIMAL(6,2) NOT NULL,
            weight_kg DECIMAL(6,2) NOT NULL,
            bmi DECIMAL(5,2) NOT NULL,
            bmi_category VARCHAR(30) NOT NULL,
            is_active TINYINT(1) DEFAULT 1
        )
    """)

    # Table 2: food_items
    cur.execute("""
        CREATE TABLE IF NOT EXISTS food_items (
            food_id VARCHAR(10) PRIMARY KEY,
            food_name VARCHAR(100) NOT NULL,
            category VARCHAR(50) NOT NULL,
            serving_type VARCHAR(30) NOT NULL,
            serving_weight_g DECIMAL(7,2) NOT NULL,
            calories DECIMAL(7,2) NOT NULL,
            protein_g DECIMAL(6,2) NOT NULL,
            carbs_g DECIMAL(6,2) NOT NULL,
            fat_g DECIMAL(6,2) NOT NULL,
            fibre_g DECIMAL(6,2) NOT NULL,
            sugar_g DECIMAL(6,2) DEFAULT 0
        )
    """)

    # Table 3: meal_records
    cur.execute("""
        CREATE TABLE IF NOT EXISTS meal_records (
            record_id INT AUTO_INCREMENT PRIMARY KEY,
            entry_date DATE NOT NULL,
            meal_number VARCHAR(20) NOT NULL,
            food_name VARCHAR(100) NOT NULL,
            quantity DECIMAL(7,2) NOT NULL,
            quantity_unit VARCHAR(30) NOT NULL,
            calculated_calories DECIMAL(7,2) NOT NULL,
            calculated_protein DECIMAL(6,2) NOT NULL,
            calculated_carbs DECIMAL(6,2) NOT NULL,
            calculated_fat DECIMAL(6,2) NOT NULL,
            calculated_fibre DECIMAL(6,2) NOT NULL
        )
    """)
    con.commit()

    # Populate food dataset if table is empty
    cur.execute("SELECT COUNT(*) FROM food_items")
    if cur.fetchone()[0] == 0:
        insert_sql = """
            INSERT INTO food_items 
            (food_id, food_name, category, serving_type, serving_weight_g, calories, protein_g, carbs_g, fat_g, fibre_g, sugar_g)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        rows = []
        for i, item in enumerate(FOOD_DATA, start=1):
            fid = f"F{i:03d}"
            rows.append((fid, item[0], item[1], item[2], item[3], item[4], item[5], item[6], item[7], item[8], item[9]))
        cur.executemany(insert_sql, rows)
        con.commit()

    cur.close()
    con.close()


def get_active_profile():
    """Fetches the latest active user profile record from MySQL."""
    try:
        con = get_connection()
        cur = con.cursor(dictionary=True)
        cur.execute("SELECT * FROM user_profile WHERE is_active = 1 ORDER BY user_id DESC LIMIT 1")
        profile = cur.fetchone()
        cur.close()
        con.close()
        if profile:
            if "height_cm" not in profile or profile["height_cm"] is None:
                profile["height_cm"] = profile.get("height_value", 0)
        return profile
    except Exception:
        return None


def save_user_profile(age, height_cm, weight_kg, bmi, category):
    """Saves user profile and marks previous records inactive."""
    con = get_connection()
    cur = con.cursor()
    cur.execute("UPDATE user_profile SET is_active = 0")

    cur.execute("SHOW COLUMNS FROM user_profile")
    columns = [col[0] for col in cur.fetchall()]

    if "height_cm" in columns:
        cur.execute("""
            INSERT INTO user_profile (age, height_cm, weight_kg, bmi, bmi_category, is_active)
            VALUES (%s, %s, %s, %s, %s, 1)
        """, (age, height_cm, weight_kg, bmi, category))
    else:
        cur.execute("""
            INSERT INTO user_profile (age, height_value, height_unit, height_m, weight_kg, bmi, bmi_category, is_active)
            VALUES (%s, %s, 'cm', %s, %s, %s, %s, 1)
        """, (age, height_cm, height_cm / 100.0, weight_kg, bmi, category))

    con.commit()
    cur.close()
    con.close()


def add_meal_record(entry_date, meal_number, food_name, qty, qty_unit, cal, pro, carbs, fat, fibre):
    """Inserts a new meal record into MySQL meal_records table."""
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO meal_records 
        (entry_date, meal_number, food_name, quantity, quantity_unit, 
         calculated_calories, calculated_protein, calculated_carbs, calculated_fat, calculated_fibre)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (entry_date, meal_number, food_name, qty, qty_unit, cal, pro, carbs, fat, fibre))
    con.commit()
    cur.close()
    con.close()


def delete_meal_record(record_id):
    """Deletes a meal record by its primary key record_id."""
    con = get_connection()
    cur = con.cursor()
    cur.execute("DELETE FROM meal_records WHERE record_id = %s", (record_id,))
    con.commit()
    cur.close()
    con.close()


def add_custom_food_record(name, category, serving_type, weight, cal, pro, carbs, fat, fibre):
    """Inserts a user-defined custom food item into food_items table."""
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM food_items")
    new_id = f"F{cur.fetchone()[0] + 1:03d}"
    cur.execute("""
        INSERT INTO food_items (food_id, food_name, category, serving_type, serving_weight_g, calories, protein_g, carbs_g, fat_g, fibre_g, sugar_g)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 0)
    """, (new_id, name, category, serving_type, weight, cal, pro, carbs, fat, fibre))
    con.commit()
    cur.close()
    con.close()


def insert_sample_history_records():
    """Inserts 5 days of realistic sample nutrition history for testing and viva demonstration."""
    sample_days = [
        (5, [
            ("Meal 1", "Oats Porridge", 1.0, "bowl", 180, 6, 32, 3, 4),
            ("Meal 2", "Roti with Dal Tadka", 2.0, "plate", 450, 16, 68, 12, 8),
            ("Meal 3", "Apple", 1.0, "piece", 95, 0.5, 25, 0.3, 4.4),
            ("Meal 4", "Paneer Bhurji & Roti", 1.5, "plate", 580, 24, 45, 28, 5)
        ]),
        (4, [
            ("Meal 1", "Idli", 2.0, "piece", 320, 10, 58, 4, 6),
            ("Meal 2", "Rajma Curry", 1.5, "bowl", 520, 18, 85, 10, 10),
            ("Meal 3", "Banana", 1.0, "piece", 160, 6, 6, 14, 3.5),
            ("Meal 4", "Mixed Vegetable Curry", 1.5, "bowl", 480, 14, 62, 16, 7)
        ]),
        (3, [
            ("Meal 1", "Poha", 1.5, "bowl", 270, 5, 48, 7, 3),
            ("Meal 2", "Chole", 1.0, "bowl", 650, 16, 75, 30, 8),
            ("Meal 3", "Orange", 1.0, "piece", 105, 1.3, 27, 0.3, 3),
            ("Meal 4", "Khichdi", 1.5, "bowl", 460, 15, 68, 12, 6)
        ]),
        (2, [
            ("Meal 1", "Upma", 2.0, "bowl", 290, 14, 36, 10, 6),
            ("Meal 2", "Paneer Butter Masala", 1.0, "bowl", 680, 22, 65, 34, 5),
            ("Meal 3", "Papaya", 1.0, "cup", 185, 4, 4, 18, 2),
            ("Meal 4", "Moong Dal", 2.0, "bowl", 440, 18, 62, 8, 7)
        ]),
        (1, [
            ("Meal 1", "Dosa (plain)", 1.5, "piece", 310, 7, 52, 9, 4),
            ("Meal 2", "Soyabean Curry", 1.5, "bowl", 540, 26, 68, 14, 9),
            ("Meal 3", "Apple", 1.0, "piece", 62, 1.2, 15, 0.2, 3),
            ("Meal 4", "Palak Paneer", 1.5, "bowl", 510, 20, 48, 22, 6)
        ]),
    ]

    con = get_connection()
    cur = con.cursor()
    today = date.today()

    for days_ago, meals in sample_days:
        log_date = str(today - timedelta(days=days_ago))
        cur.execute("DELETE FROM meal_records WHERE entry_date = %s", (log_date,))
        for m_num, f_name, qty, unit, cal, pro, carbs, fat, fibre in meals:
            cur.execute("""
                INSERT INTO meal_records 
                (entry_date, meal_number, food_name, quantity, quantity_unit,
                 calculated_calories, calculated_protein, calculated_carbs, calculated_fat, calculated_fibre)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (log_date, m_num, f_name, qty, unit, cal, pro, carbs, fat, fibre))

    con.commit()
    cur.close()
    con.close()


# =====================================================================
# SECTION 3: PANDAS DATA HANDLING & SQL QUERIES (Class 12 IP: Unit 1 & 2)
# =====================================================================

def get_meals_dataframe(entry_date):
    """
    Fetches meal records using SQL EQUI-JOIN with food_items table.
    Demonstrates: SQL JOIN, Pandas DataFrame creation, type conversion.
    """
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        SELECT m.record_id, m.entry_date, m.meal_number, m.food_name, 
               m.quantity, m.quantity_unit, m.calculated_calories, 
               m.calculated_protein, m.calculated_carbs, m.calculated_fat, m.calculated_fibre,
               f.category
        FROM meal_records m
        LEFT JOIN food_items f ON m.food_name = f.food_name
        WHERE m.entry_date = %s 
        ORDER BY m.meal_number, m.record_id
    """, (entry_date,))
    data = cur.fetchall()
    columns = [col[0] for col in cur.description] if cur.description else []
    cur.close()
    con.close()

    df = pd.DataFrame(data, columns=columns)
    if not df.empty:
        num_cols = ['calculated_calories', 'calculated_protein', 'calculated_carbs', 'calculated_fat', 'calculated_fibre', 'quantity']
        for col in num_cols:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
    return df


def get_meal_summary_dataframe(entry_date):
    """
    Fetches meal-wise aggregated nutrition summary using SQL GROUP BY.
    Demonstrates: SQL GROUP BY, SUM(), Pandas DataFrame.
    """
    try:
        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            SELECT meal_number,
                   SUM(calculated_calories) AS calculated_calories,
                   SUM(calculated_protein) AS calculated_protein,
                   SUM(calculated_carbs) AS calculated_carbs,
                   SUM(calculated_fat) AS calculated_fat,
                   SUM(calculated_fibre) AS calculated_fibre
            FROM meal_records
            WHERE entry_date = %s
            GROUP BY meal_number
            ORDER BY meal_number
        """, (entry_date,))
        data = cur.fetchall()
        columns = [col[0] for col in cur.description] if cur.description else []
        cur.close()
        con.close()
    except Exception:
        return pd.DataFrame()

    if not data:
        return pd.DataFrame()

    df_summary = pd.DataFrame(data, columns=columns)
    num_cols = ['calculated_calories', 'calculated_protein', 'calculated_carbs', 'calculated_fat', 'calculated_fibre']
    for col in num_cols:
        df_summary[col] = pd.to_numeric(df_summary[col], errors='coerce').fillna(0)

    return df_summary


def get_history_dataframe():
    """
    Fetches aggregated daily nutrition history using SQL GROUP BY.
    Demonstrates: SQL GROUP BY, SUM(), COUNT(DISTINCT), ORDER BY DESC.
    """
    try:
        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            SELECT entry_date,
                   COUNT(DISTINCT meal_number) AS meal_count,
                   SUM(calculated_calories) AS calculated_calories,
                   SUM(calculated_protein) AS calculated_protein,
                   SUM(calculated_carbs) AS calculated_carbs,
                   SUM(calculated_fat) AS calculated_fat,
                   SUM(calculated_fibre) AS calculated_fibre
            FROM meal_records
            GROUP BY entry_date
            ORDER BY entry_date DESC
        """)
        data = cur.fetchall()
        columns = [col[0] for col in cur.description] if cur.description else []
        cur.close()
        con.close()
    except Exception:
        return pd.DataFrame()

    if not data:
        return pd.DataFrame()

    df_history = pd.DataFrame(data, columns=columns)
    num_cols = ['calculated_calories', 'calculated_protein', 'calculated_carbs', 'calculated_fat', 'calculated_fibre']
    for col in num_cols:
        df_history[col] = pd.to_numeric(df_history[col], errors='coerce').fillna(0)

    return df_history


def get_foods_dataframe(search_query="", category=""):
    """
    Loads food database into Pandas DataFrame and filters using boolean indexing.
    Demonstrates: df[df['col'].str.contains()] and conditional filtering.
    """
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        SELECT food_id, food_name, category, serving_type, serving_weight_g,
               calories, protein_g, carbs_g, fat_g, fibre_g
        FROM food_items
        ORDER BY food_name
    """)
    data = cur.fetchall()
    columns = [col[0] for col in cur.description] if cur.description else []
    cur.close()
    con.close()

    df_foods = pd.DataFrame(data, columns=columns)
    if df_foods.empty:
        return df_foods

    for col in ['serving_weight_g', 'calories', 'protein_g', 'carbs_g', 'fat_g', 'fibre_g']:
        df_foods[col] = pd.to_numeric(df_foods[col], errors='coerce').fillna(0)

    if search_query.strip():
        df_foods = df_foods[df_foods['food_name'].str.contains(search_query.strip(), case=False, na=False)]
    if category and category != "All categories":
        df_foods = df_foods[df_foods['category'] == category]

    return df_foods


def get_descriptive_stats():
    """
    Computes summary descriptive statistics using Pandas DataFrame methods.
    Demonstrates: df.mean(), df.max(), df.min(), df.idxmax().
    """
    try:
        df_history = get_history_dataframe()
        if df_history.empty or 'calculated_calories' not in df_history.columns:
            return None

        avg_cal = round(float(df_history['calculated_calories'].mean()), 1)
        max_cal = round(float(df_history['calculated_calories'].max()), 1)
        min_cal = round(float(df_history['calculated_calories'].min()), 1)
        avg_pro = round(float(df_history['calculated_protein'].mean()), 1)

        max_idx = df_history['calculated_calories'].idxmax()
        max_date = str(df_history.loc[max_idx, 'entry_date'])

        return {
            "avg_calories": avg_cal,
            "max_calories": max_cal,
            "max_date": max_date,
            "min_calories": min_cal,
            "avg_protein": avg_pro,
            "total_days": int(len(df_history))
        }
    except Exception:
        return None


def get_daily_nutrition_totals(df_meals):
    """Calculates column sums using Pandas DataFrame .sum() method."""
    if df_meals.empty:
        return {"calories": 0.0, "protein_g": 0.0, "carbs_g": 0.0, "fat_g": 0.0, "fibre_g": 0.0}
    return {
        "calories": round(df_meals['calculated_calories'].sum(), 1),
        "protein_g": round(df_meals['calculated_protein'].sum(), 1),
        "carbs_g": round(df_meals['calculated_carbs'].sum(), 1),
        "fat_g": round(df_meals['calculated_fat'].sum(), 1),
        "fibre_g": round(df_meals['calculated_fibre'].sum(), 1)
    }


# =====================================================================
# SECTION 4: PANDAS CSV IMPORT & EXPORT (Class 12 IP: Unit 1)
# =====================================================================
# Sumita Arora Chapter: Data Handling using Pandas (read_csv, to_csv)

def export_dataframe_to_csv(df, default_filename="export.csv", title="Export Data to CSV"):
    """
    Exports a given Pandas DataFrame to a CSV file selected by the user.
    Demonstrates: df.to_csv(filepath, index=False)
    """
    if df.empty:
        messagebox.showwarning("Empty Data", "There is no data available to export.")
        return

    filepath = filedialog.asksaveasfilename(
        title=title,
        defaultextension=".csv",
        initialfile=default_filename,
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
    )
    if not filepath:
        return

    try:
        df.to_csv(filepath, index=False)
        messagebox.showinfo("Export Successful", f"Successfully exported data to:\n{os.path.basename(filepath)}")
    except Exception as e:
        messagebox.showerror("Export Error", f"Could not save CSV file:\n{e}")


def export_day_meals_csv(entry_date):
    """Exports meals for a specific date (Meal-wise records) to CSV."""
    df_meals = get_meals_dataframe(entry_date)
    export_dataframe_to_csv(df_meals, default_filename=f"meals_{entry_date}.csv", title="Export Day Meals to CSV")


def export_history_csv():
    """Exports daily aggregated nutrition history (Day-wise records) to CSV."""
    df_history = get_history_dataframe()
    export_dataframe_to_csv(df_history, default_filename="nutrition_history_daywise.csv", title="Export Day-wise History to CSV")


def export_foods_csv():
    """Exports complete food composition database to CSV."""
    df_foods = get_foods_dataframe()
    export_dataframe_to_csv(df_foods, default_filename="food_items_database.csv", title="Export Food Database to CSV")


def import_foods_from_csv():
    """
    Imports food items from a CSV file into MySQL food_items table.
    Demonstrates: pd.read_csv() and bulk MySQL insertion.
    """
    filepath = filedialog.askopenfilename(
        title="Import Food Items from CSV",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
    )
    if not filepath:
        return False

    try:
        df_csv = pd.read_csv(filepath)
        required_cols = ['food_name', 'category', 'serving_type', 'serving_weight_g', 'calories', 'protein_g', 'carbs_g', 'fat_g', 'fibre_g']
        for col in required_cols:
            if col not in df_csv.columns:
                messagebox.showerror("Invalid CSV", f"CSV is missing required column: '{col}'.")
                return False

        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT COUNT(*) FROM food_items")
        current_count = cur.fetchone()[0]

        insert_sql = """
            INSERT INTO food_items 
            (food_id, food_name, category, serving_type, serving_weight_g, calories, protein_g, carbs_g, fat_g, fibre_g, sugar_g)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 0)
        """
        rows = []
        for i, r in df_csv.iterrows():
            fid = f"F{current_count + i + 1:03d}"
            rows.append((
                fid, str(r['food_name']), str(r['category']), str(r['serving_type']),
                float(r['serving_weight_g']), float(r['calories']), float(r['protein_g']),
                float(r['carbs_g']), float(r['fat_g']), float(r['fibre_g'])
            ))

        cur.executemany(insert_sql, rows)
        con.commit()
        cur.close()
        con.close()

        messagebox.showinfo("Import Successful", f"Successfully imported {len(rows)} food items from CSV!")
        return True
    except Exception as e:
        messagebox.showerror("Import Error", f"Failed to import CSV:\n{e}")
        return False


def import_meals_from_csv():
    """
    Imports logged meal records from a CSV file into MySQL meal_records table.
    Demonstrates: pd.read_csv() and inserting into meal_records.
    """
    filepath = filedialog.askopenfilename(
        title="Import Meal Records from CSV",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
    )
    if not filepath:
        return False

    try:
        df_csv = pd.read_csv(filepath)
        required_cols = ['entry_date', 'meal_number', 'food_name', 'quantity', 'quantity_unit',
                         'calculated_calories', 'calculated_protein', 'calculated_carbs', 'calculated_fat', 'calculated_fibre']
        for col in required_cols:
            if col not in df_csv.columns:
                messagebox.showerror("Invalid CSV", f"CSV is missing required column: '{col}'.")
                return False

        con = get_connection()
        cur = con.cursor()
        insert_sql = """
            INSERT INTO meal_records 
            (entry_date, meal_number, food_name, quantity, quantity_unit, 
             calculated_calories, calculated_protein, calculated_carbs, calculated_fat, calculated_fibre)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        rows = []
        for idx, r in df_csv.iterrows():
            rows.append((
                str(r['entry_date']), str(r['meal_number']), str(r['food_name']),
                float(r['quantity']), str(r['quantity_unit']), float(r['calculated_calories']),
                float(r['calculated_protein']), float(r['calculated_carbs']),
                float(r['calculated_fat']), float(r['calculated_fibre'])
            ))

        cur.executemany(insert_sql, rows)
        con.commit()
        cur.close()
        con.close()

        messagebox.showinfo("Import Successful", f"Successfully imported {len(rows)} meal records from CSV!")
        return True
    except Exception as e:
        messagebox.showerror("Import Error", f"Failed to import CSV:\n{e}")
        return False


# =====================================================================
# SECTION 5: FORMULAS & PYTHON LOGIC (Class 11 IP & AI Syllabus)
# =====================================================================

def calculate_bmi(weight_kg, height_cm):
    """BMI Formula: weight (kg) / [height (m)]^2."""
    height_m = height_cm / 100.0
    if height_m <= 0:
        return 0.0
    return round(weight_kg / (height_m ** 2), 1)


def get_bmi_category(bmi):
    """Categorizes BMI using standard if-elif-else statements."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25.0:
        return "Normal range"
    elif bmi < 30.0:
        return "Overweight"
    else:
        return "Obesity range"


def get_nutrition_insights(totals, meal_count):
    """Rule-based decision logic to provide dietary recommendations."""
    insights = []
    if meal_count > 0 and totals["protein_g"] >= 45:
        insights.append("Your recorded meals include high protein items today.")
    if totals["fibre_g"] < 15:
        insights.append("Consider adding more fibre-rich foods like vegetables and whole grains.")
    if totals["calories"] > 2500:
        insights.append(f"Recorded calorie intake is on the higher side today ({totals['calories']:.0f} kcal).")
    if not insights:
        insights.append("Your recorded meals show a balanced nutritional profile today.")
    return insights


# =====================================================================
# SECTION 6: DATA VISUALIZATION (Class 12 IP Syllabus: Matplotlib Pyplot)
# =====================================================================

CHART_COLORS = ["#2F6F4E", "#E8A33D", "#6B8F9E", "#B0574D", "#8AA678"]
METRIC_LABELS = {
    "calories": "Calories (kcal)", "protein_g": "Protein (g)",
    "carbs_g": "Carbohydrates (g)", "fat_g": "Fat (g)", "fibre_g": "Fibre (g)"
}
METRIC_COLUMNS = {
    "calories": "calculated_calories", "protein_g": "calculated_protein",
    "carbs_g": "calculated_carbs", "fat_g": "calculated_fat", "fibre_g": "calculated_fibre"
}


def new_figure():
    """Helper function to create a clean Matplotlib Figure."""
    plt.clf()
    plt.close('all')
    fig = plt.figure(figsize=(6.6, 4.1), dpi=100)
    fig.patch.set_facecolor("#FFFFFF")
    return fig


def plot_meal_wise_chart(entry_date, metric, chart_type):
    """Plots a Bar, Horizontal Bar (barh), or Line plot of nutrient totals grouped by meal."""
    df_meals = get_meal_summary_dataframe(entry_date)
    if df_meals.empty:
        return None, "No meals recorded for this date yet."

    col = METRIC_COLUMNS[metric]
    meal_names = df_meals['meal_number']
    meal_values = df_meals[col]

    fig = new_figure()
    label = METRIC_LABELS[metric]

    if chart_type == "line":
        plt.plot(meal_names, meal_values, marker="o", color=CHART_COLORS[0], linewidth=2)
        plt.title(f"{label} by Meal - {entry_date}")
        plt.xlabel("Meal")
        plt.ylabel(label)
    elif chart_type == "barh":
        plt.barh(meal_names, meal_values, color=CHART_COLORS[0])
        plt.title(f"{label} by Meal (Horizontal Bar) - {entry_date}")
        plt.xlabel(label)
        plt.ylabel("Meal")
    else:
        plt.bar(meal_names, meal_values, color=CHART_COLORS[0])
        plt.title(f"{label} by Meal - {entry_date}")
        plt.xlabel("Meal")
        plt.ylabel(label)

    plt.tight_layout()
    return fig, None


def plot_day_wise_chart(metric, chart_type):
    """Plots a trend of daily nutrient totals using Pandas history DataFrame."""
    df_history = get_history_dataframe()
    if df_history.empty:
        return None, "No saved days yet. Save a day to see trends here."

    col = METRIC_COLUMNS[metric]
    df_history.sort_values(by='entry_date', ascending=True, inplace=True)

    fig = new_figure()
    label = METRIC_LABELS[metric]
    date_labels = df_history['entry_date'].astype(str)
    values = df_history[col]

    if chart_type == "line":
        plt.plot(date_labels, values, marker="o", color=CHART_COLORS[0], linewidth=2)
        plt.title(f"{label} - Day-wise Trend")
        plt.xlabel("Date")
        plt.ylabel(label)
        plt.xticks(rotation=30)
    elif chart_type == "barh":
        plt.barh(date_labels, values, color=CHART_COLORS[0])
        plt.title(f"{label} - Day-wise Trend (Horizontal Bar)")
        plt.xlabel(label)
        plt.ylabel("Date")
    else:
        plt.bar(date_labels, values, color=CHART_COLORS[0])
        plt.title(f"{label} - Day-wise Trend")
        plt.xlabel("Date")
        plt.ylabel(label)
        plt.xticks(rotation=30)

    plt.tight_layout()
    return fig, None


def plot_database_histogram(metric):
    """Plots a Histogram of food nutrient distribution directly from DataFrame."""
    df_foods = get_foods_dataframe()
    if df_foods.empty:
        return None, "Food database is empty."

    fig = new_figure()
    label = METRIC_LABELS[metric]
    plt.hist(df_foods[metric], bins=20, color=CHART_COLORS[0], edgecolor="white")
    plt.title(f"Distribution of {label} Across Food Database")
    plt.xlabel(label)
    plt.ylabel("Number of Food Items")
    plt.tight_layout()
    return fig, None


# =====================================================================
# SECTION 7: TKINTER GUI APPLICATION (Pure Procedural Python)
# =====================================================================
# Completely procedural Tkinter code without any classes or self.
# Easy for Class 12 IP students to understand and explain in viva.

BG = "#FAFAF7"
SIDEBAR_BG = "#16211B"
SIDEBAR_ACTIVE = "#21322A"
SIDEBAR_TEXT = "#E2E8E4"
PRIMARY = "#2F6F4E"
ACCENT_SOFT = "#FBEBD2"
CARD_BG = "#FFFFFF"
BORDER = "#E3E7E2"
INK = "#1C2521"
MUTED = "#5B6660"
FAINT = "#5F6B64"
DANGER = "#B0574D"
DANGER_SOFT = "#F5E2DE"

BTN_TEXT_DARK = "#111111"
BTN_PRIMARY_FG = BTN_TEXT_DARK
BTN_PRIMARY_BG = CARD_BG

NUTRIENT_COLOR = {
    "calories": INK, "protein_g": PRIMARY, "carbs_g": "#6B8F9E",
    "fat_g": DANGER, "fibre_g": "#C9A227"
}
NUTRIENT_LABEL = {
    "calories": "Calories", "protein_g": "Protein", "carbs_g": "Carbohydrates",
    "fat_g": "Fat", "fibre_g": "Fibre"
}
NUTRIENT_UNIT = {
    "calories": "kcal", "protein_g": "g", "carbs_g": "g", "fat_g": "g", "fibre_g": "g"
}

FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_H2 = ("Segoe UI", 12, "bold")
FONT_BODY = ("Segoe UI", 10)
FONT_BODY_BOLD = ("Segoe UI", 10, "bold")
FONT_SMALL = ("Segoe UI", 9)
FONT_SMALL_BOLD = ("Segoe UI", 9, "bold")
FONT_MONO = ("Consolas", 12, "bold")


def format_num(val):
    """Formats numeric value to 1 decimal place or integer."""
    try:
        n = round(float(val), 1)
        if n == int(n):
            return str(int(n))
        return str(n)
    except Exception:
        return str(val)


def create_button(parent, text, command, bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=12, pady=6):
    """
    Creates a cross-platform styled button using standard Tkinter Label.
    Fixes macOS Aqua bugs where native buttons render white with invisible text.
    """
    btn = tk.Label(parent, text=text, bg=bg, fg=fg, font=font,
                   padx=padx, pady=pady, cursor="hand2", relief="solid", bd=1)
    if bg == CARD_BG:
        btn.config(highlightbackground=BORDER, highlightthickness=1, bd=0)
    elif bg == PRIMARY:
        btn.config(highlightbackground="#24583E", highlightthickness=1, bd=0)
    elif bg == DANGER_SOFT:
        btn.config(highlightbackground=DANGER, highlightthickness=1, bd=0)

    btn.bind("<Button-1>", lambda e: command() if command else None)

    hover_bg = "#23553C" if bg == PRIMARY else ("#E8EDE9" if bg == CARD_BG else ("#ECCEC7" if bg == DANGER_SOFT else bg))
    btn.bind("<Enter>", lambda e: btn.config(bg=hover_bg))
    btn.bind("<Leave>", lambda e: btn.config(bg=bg))
    return btn


# ---- Global Application Variables & References ----
root = None
container = None
topbar_title = None
pages = {}
nav_buttons = {}
current_profile = None
current_active_page = "dashboard"

# Sidebar widgets
sidebar_profile_box = None
lbl_prof_heading = None
sidebar_bmi_label = None
sidebar_history_frame = None

# Dashboard page widgets
dash_labels = {}
dash_meals_container = None
dash_insights_container = None

# Add Meal page widgets
meal_date_var = None
meal_num_var = None
search_var = None
search_list = None
selected_panel = None
meal_tree = None
selected_food_row = None
cached_search_df = None
qty_input_var = None

# Summary page widgets
summary_date_var = None
summary_stats_box = None
summary_tree = None
summary_console_rows = []

# Analytics page widgets
scope_var = None
metric_var = None
chart_type_var = None
analytics_date_var = None
stats_summary_box = None
chart_frame = None

# Food DB page widgets
db_q_var = None
db_cat_var = None
db_cat_cb = None
food_tree = None

# History page widgets
hist_tree = None

# Profile page widgets
prof_info_box = None
onboarding_win = None
age_var = None
height_var = None
weight_var = None
is_editing_profile = False


# =====================================================================
# NAVIGATION & PAGE CONTROLLER
# =====================================================================

def update_sidebar_bmi():
    """Updates the BMI and category text in the bottom-left sidebar card."""
    global sidebar_bmi_label
    if sidebar_bmi_label is None:
        return
    p = get_active_profile()
    if p and "bmi" in p and p["bmi"]:
        cat = p.get("bmi_category", "")
        sidebar_bmi_label.config(text=f"BMI {format_num(p['bmi'])} - {cat}")
    else:
        sidebar_bmi_label.config(text="Click to set up BMI")


def refresh_sidebar_history():
    """Shows recent saved days in the sidebar."""
    if sidebar_history_frame is None:
        return
    for w in sidebar_history_frame.winfo_children():
        w.destroy()
    df_h = get_history_dataframe()
    if df_h.empty:
        tk.Label(sidebar_history_frame, text="No saved days yet.", font=FONT_SMALL, bg=SIDEBAR_BG, fg="#707D76").pack(anchor="w", padx=6)
    else:
        for idx, r in df_h.head(5).iterrows():
            d_str = str(r['entry_date'])
            lbl = tk.Label(sidebar_history_frame, text=f"• {d_str}", font=FONT_SMALL, bg=SIDEBAR_BG, fg="#C9D2CB", anchor="w", cursor="hand2")
            lbl.pack(fill="x", padx=6, pady=2)
            lbl.bind("<Button-1>", lambda e, ds=d_str: load_history_day_in_summary(ds))


def load_history_day_in_summary(entry_date_str):
    """Loads a clicked historical day directly into the summary view."""
    if summary_date_var:
        summary_date_var.set(entry_date_str)
    show_page("summary")


def show_page(name):
    """Switches the visible page frame and refreshes its content."""
    global current_active_page
    current_active_page = name

    if name in pages:
        pages[name].tkraise()

    # Update sidebar navigation item colors
    for n, lbl in nav_buttons.items():
        if n == name:
            lbl.config(bg=SIDEBAR_ACTIVE, fg="white")
        else:
            lbl.config(bg=SIDEBAR_BG, fg=SIDEBAR_TEXT)

    # Highlight or un-highlight bottom-left profile card
    if sidebar_profile_box is not None:
        if name == "profile":
            sidebar_profile_box.config(bg=SIDEBAR_ACTIVE)
            if lbl_prof_heading:
                lbl_prof_heading.config(bg=SIDEBAR_ACTIVE)
            if sidebar_bmi_label:
                sidebar_bmi_label.config(bg=SIDEBAR_ACTIVE)
        else:
            sidebar_profile_box.config(bg=SIDEBAR_BG)
            if lbl_prof_heading:
                lbl_prof_heading.config(bg=SIDEBAR_BG)
            if sidebar_bmi_label:
                sidebar_bmi_label.config(bg=SIDEBAR_BG)

    # Update topbar title and call page refresh function
    if name == "dashboard":
        topbar_title.config(text="Your Nutrition Dashboard")
        refresh_dashboard()
    elif name == "add-meal":
        topbar_title.config(text="Add a Meal")
        refresh_meal_tree()
    elif name == "summary":
        topbar_title.config(text="Nutrition Summary")
        refresh_summary()
    elif name == "analytics":
        topbar_title.config(text="Analytics & Visual Charts")
        refresh_analytics()
    elif name == "food-db":
        topbar_title.config(text="Food Database")
        refresh_food_db()
    elif name == "history":
        topbar_title.config(text="Nutrition History")
        refresh_history()
    elif name == "profile":
        topbar_title.config(text="Your Profile")
        refresh_profile()

    update_sidebar_bmi()
    refresh_sidebar_history()


# =====================================================================
# PAGE 1: DASHBOARD
# =====================================================================

def build_dashboard_page(parent):
    global dash_labels, dash_meals_container, dash_insights_container

    # Row of 5 Nutrition Metric Cards
    cards_row = tk.Frame(parent, bg=BG)
    cards_row.pack(fill="x", pady=(0, 16))
    dash_labels = {}

    nutrients = ["calories", "protein_g", "carbs_g", "fat_g", "fibre_g"]
    for i, key in enumerate(nutrients):
        pad_left = 0 if i == 0 else 8
        card = tk.Frame(cards_row, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=14, pady=12)
        card.grid(row=0, column=i, sticky="nsew", padx=(pad_left, 0))
        cards_row.grid_columnconfigure(i, weight=1)

        tk.Label(card, text=NUTRIENT_LABEL[key].upper(), font=FONT_SMALL_BOLD, bg=CARD_BG, fg=FAINT).pack(anchor="w")
        lbl = tk.Label(card, text="0", font=FONT_MONO, bg=CARD_BG, fg=NUTRIENT_COLOR[key])
        lbl.pack(anchor="w", pady=(4, 0))
        dash_labels[key] = lbl

    # Today's Meals Box
    meals_card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=16)
    meals_card.pack(fill="x", pady=(0, 16))

    m_head = tk.Frame(meals_card, bg=CARD_BG)
    m_head.pack(fill="x", pady=(0, 12))
    tk.Label(m_head, text="Today's Meals", font=FONT_H2, bg=CARD_BG, fg=INK).pack(side="left")
    create_button(m_head, text="+ Add Meal", command=lambda: show_page("add-meal"),
                  bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=14, pady=5).pack(side="right")

    dash_meals_container = tk.Frame(meals_card, bg=CARD_BG)
    dash_meals_container.pack(fill="x")

    # Rule-Based Dietary Insights Box
    ins_card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=16)
    ins_card.pack(fill="both", expand=True)
    tk.Label(ins_card, text="Nutrition Insights (AI & Rules)", font=FONT_H2, bg=CARD_BG, fg=INK).pack(anchor="w", pady=(0, 10))

    dash_insights_container = tk.Frame(ins_card, bg=CARD_BG)
    dash_insights_container.pack(fill="x")


def refresh_dashboard():
    today_str = str(date.today())
    df_meals = get_meals_dataframe(today_str)
    totals = get_daily_nutrition_totals(df_meals)

    for k in ["calories", "protein_g", "carbs_g", "fat_g", "fibre_g"]:
        dash_labels[k].config(text=f"{format_num(totals[k])} {NUTRIENT_UNIT[k]}")

    for w in dash_meals_container.winfo_children():
        w.destroy()
    for w in dash_insights_container.winfo_children():
        w.destroy()

    if df_meals.empty:
        empty_box = tk.Frame(dash_meals_container, bg=CARD_BG, pady=14)
        empty_box.pack(fill="x")
        tk.Label(empty_box, text="No meals recorded today.", font=FONT_BODY_BOLD, bg=CARD_BG, fg=INK).pack()
        tk.Label(empty_box, text="Start tracking your first meal.", font=FONT_SMALL, bg=CARD_BG, fg=MUTED).pack(pady=(2, 6))
        create_button(empty_box, text="+ Add Meal", command=lambda: show_page("add-meal"),
                      bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=16, pady=7).pack()
        tk.Label(dash_insights_container, text="Add a meal to see insights here.",
                 font=FONT_BODY, bg=CARD_BG, fg=MUTED).pack(anchor="w")
        return

    df_summary = get_meal_summary_dataframe(today_str)
    for idx, r in df_summary.iterrows():
        meal_num = r['meal_number']
        meal_cals = r['calculated_calories']

        meal_items = df_meals[df_meals['meal_number'] == meal_num]
        foods_list = ", ".join(meal_items['food_name'].tolist())

        row = tk.Frame(dash_meals_container, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, pady=6, padx=10)
        row.pack(fill="x", pady=3)
        tk.Label(row, text=meal_num, font=FONT_BODY_BOLD, bg=CARD_BG, fg=INK).pack(side="left")
        tk.Label(row, text=f"  ({foods_list})", font=FONT_SMALL, bg=CARD_BG, fg=MUTED).pack(side="left")
        tk.Label(row, text=f"{format_num(meal_cals)} kcal", font=FONT_MONO, bg=CARD_BG, fg=INK).pack(side="right")

    insights = get_nutrition_insights(totals, len(df_summary))
    for msg in insights:
        bar = tk.Frame(dash_insights_container, bg=ACCENT_SOFT, padx=10, pady=8)
        bar.pack(fill="x", pady=2)
        tk.Label(bar, text=msg, font=FONT_BODY_BOLD, bg=ACCENT_SOFT, fg="#6b4a12").pack(anchor="w")


# =====================================================================
# PAGE 2: ADD MEAL
# =====================================================================

def build_add_meal_page(parent):
    global meal_date_var, meal_num_var, search_var, search_list, selected_panel, meal_tree

    parent.grid_columnconfigure(0, weight=3)
    parent.grid_columnconfigure(1, weight=2)
    parent.grid_rowconfigure(0, weight=1)

    # Left Column: Inputs & Food Search
    left = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=18)
    left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

    tk.Label(left, text="Add a Meal", font=FONT_H2, bg=CARD_BG, fg=INK).pack(anchor="w", pady=(0, 12))

    dm_row = tk.Frame(left, bg=CARD_BG)
    dm_row.pack(fill="x", pady=(0, 12))

    tk.Label(dm_row, text="Date (YYYY-MM-DD):", font=FONT_SMALL_BOLD, bg=CARD_BG, fg=MUTED).pack(side="left")
    meal_date_var = tk.StringVar(value=str(date.today()))
    ttk.Entry(dm_row, textvariable=meal_date_var, width=12).pack(side="left", padx=(4, 16))

    tk.Label(dm_row, text="Meal:", font=FONT_SMALL_BOLD, bg=CARD_BG, fg=MUTED).pack(side="left")
    meal_num_var = tk.StringVar(value="Meal 1")
    meal_cb = ttk.Combobox(dm_row, textvariable=meal_num_var, state="readonly", width=10,
                           values=["Meal 1", "Meal 2", "Meal 3", "Meal 4", "Meal 5", "Meal 6", "Custom"])
    meal_cb.pack(side="left", padx=4)
    meal_cb.bind("<<ComboboxSelected>>", lambda e: refresh_meal_tree())

    tk.Label(left, text="Search Food (Filtered with Pandas):", font=FONT_SMALL_BOLD, bg=CARD_BG, fg=MUTED).pack(anchor="w", pady=(8, 2))
    search_var = tk.StringVar()
    s_entry = ttk.Entry(left, textvariable=search_var)
    s_entry.pack(fill="x")
    s_entry.bind("<KeyRelease>", on_search_key)

    search_list = tk.Listbox(left, height=5, font=FONT_BODY)
    search_list.bind("<<ListboxSelect>>", on_search_select)

    create_button(left, text="+ Add Custom Food", command=lambda: open_custom_food_dialog(context="meal"),
                  bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, pady=6).pack(fill="x", pady=(8, 4))

    selected_panel = tk.Frame(left, bg=BG, highlightbackground=BORDER, highlightthickness=1, padx=12, pady=12)
    selected_panel.pack(fill="x", pady=(10, 0))

    # Right Column: Meal Summary Table
    right = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=18)
    right.grid(row=0, column=1, sticky="nsew")

    tk.Label(right, text="Meal Summary", font=FONT_H2, bg=CARD_BG, fg=INK).pack(anchor="w", pady=(0, 10))

    meal_tree = ttk.Treeview(right, columns=("food", "qty", "cal"), show="headings", height=12)
    meal_tree.heading("food", text="Food")
    meal_tree.heading("qty", text="Quantity")
    meal_tree.heading("cal", text="Calories")
    meal_tree.column("food", width=140)
    meal_tree.column("qty", width=80, anchor="center")
    meal_tree.column("cal", width=70, anchor="e")
    meal_tree.pack(fill="both", expand=True, pady=(0, 10))

    create_button(right, text="Remove Selected Item", command=remove_meal_item_action,
                  bg=DANGER_SOFT, fg=DANGER, font=FONT_SMALL_BOLD, pady=6).pack(fill="x", pady=2)

    create_button(right, text="Save Meal", command=lambda: messagebox.showinfo("Saved", "Meal saved successfully!"),
                  bg=PRIMARY, fg="white", font=FONT_BODY_BOLD, pady=8).pack(fill="x", pady=(4, 0))


def on_search_key(event=None):
    global cached_search_df
    q = search_var.get().strip()
    search_list.pack_forget()
    if not q:
        return
    df_found = get_foods_dataframe(search_query=q)
    cached_search_df = df_found
    search_list.delete(0, "end")
    for idx, row in df_found.iterrows():
        search_list.insert("end", f"{row['food_name']} ({format_num(row['calories'])} kcal / {row['serving_type']})")
    search_list.pack(fill="x", pady=4)


def on_search_select(event=None):
    global selected_food_row
    sel = search_list.curselection()
    if not sel or cached_search_df is None or cached_search_df.empty:
        return
    selected_food_row = cached_search_df.iloc[sel[0]]
    search_list.pack_forget()
    search_var.set(selected_food_row["food_name"])
    render_selected_food()


def render_selected_food():
    global qty_input_var
    for w in selected_panel.winfo_children():
        w.destroy()
    if selected_food_row is None:
        return

    f = selected_food_row
    tk.Label(selected_panel, text=f["food_name"], font=FONT_BODY_BOLD, bg=BG, fg=INK).pack(anchor="w")
    tk.Label(selected_panel, text=f"1 {f['serving_type']} = ~{format_num(f['serving_weight_g'])}g",
             font=FONT_SMALL, bg=BG, fg=FAINT).pack(anchor="w", pady=(0, 6))

    q_row = tk.Frame(selected_panel, bg=BG)
    q_row.pack(anchor="w", pady=4)
    tk.Label(q_row, text="Quantity (Servings):", font=FONT_SMALL_BOLD, bg=BG).pack(side="left")
    qty_input_var = tk.StringVar(value="1")
    ttk.Entry(q_row, textvariable=qty_input_var, width=6).pack(side="left", padx=6)

    create_button(selected_panel, text="Add to Meal", command=add_food_to_meal_action,
                  bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=14, pady=5).pack(anchor="e", pady=(6, 0))


def add_food_to_meal_action():
    global selected_food_row
    try:
        qty = float(qty_input_var.get())
        if qty <= 0:
            raise ValueError
    except Exception:
        messagebox.showerror("Error", "Please enter a valid quantity greater than 0.")
        return

    f = selected_food_row
    cal = round(float(f["calories"]) * qty, 1)
    pro = round(float(f["protein_g"]) * qty, 1)
    carbs = round(float(f["carbs_g"]) * qty, 1)
    fat = round(float(f["fat_g"]) * qty, 1)
    fibre = round(float(f["fibre_g"]) * qty, 1)

    edate = meal_date_var.get().strip()
    mnum = meal_num_var.get()

    add_meal_record(edate, mnum, f["food_name"], qty, f["serving_type"], cal, pro, carbs, fat, fibre)

    messagebox.showinfo("Success", f"{f['food_name']} added to {mnum}!")
    selected_food_row = None
    search_var.set("")
    for w in selected_panel.winfo_children():
        w.destroy()
    refresh_meal_tree()


def refresh_meal_tree():
    edate = meal_date_var.get().strip()
    mnum = meal_num_var.get()
    df_meals = get_meals_dataframe(edate)

    meal_tree.delete(*meal_tree.get_children())
    if not df_meals.empty:
        df_filtered = df_meals[df_meals['meal_number'] == mnum]
        for idx, r in df_filtered.iterrows():
            meal_tree.insert("", "end", iid=str(r["record_id"]),
                             values=(r["food_name"], f"{format_num(r['quantity'])} {r['quantity_unit']}",
                                     format_num(r["calculated_calories"])))


def remove_meal_item_action():
    sel = meal_tree.selection()
    if not sel:
        messagebox.showinfo("Select Item", "Please select an item from the list to remove.")
        return
    delete_meal_record(int(sel[0]))
    refresh_meal_tree()


# =====================================================================
# PAGE 3: NUTRITION SUMMARY
# =====================================================================

def build_summary_page(parent):
    global summary_date_var, summary_stats_box, summary_tree

    top_card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=16)
    top_card.pack(fill="x", pady=(0, 16))

    h_row = tk.Frame(top_card, bg=CARD_BG)
    h_row.pack(fill="x", pady=(0, 10))
    tk.Label(h_row, text="Nutrition Summary", font=FONT_H2, bg=CARD_BG, fg=INK).pack(side="left")

    d_ctrl = tk.Frame(h_row, bg=CARD_BG)
    d_ctrl.pack(side="right")
    summary_date_var = tk.StringVar(value=str(date.today()))
    ttk.Entry(d_ctrl, textvariable=summary_date_var, width=12).pack(side="left")
    create_button(d_ctrl, text="Load", command=refresh_summary,
                  bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, padx=10, pady=4).pack(side="left", padx=4)

    # CSV Export Button for Selected Day
    create_button(d_ctrl, text="Export Day to CSV", command=lambda: export_day_meals_csv(summary_date_var.get().strip()),
                  bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="left", padx=4)

    summary_stats_box = tk.Frame(top_card, bg=CARD_BG)
    summary_stats_box.pack(fill="x")

    # Breakdown Table
    breakdown_card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=16)
    breakdown_card.pack(fill="both", expand=True, pady=(0, 16))

    b_head = tk.Frame(breakdown_card, bg=CARD_BG)
    b_head.pack(fill="x", pady=(0, 10))
    tk.Label(b_head, text="Meal-wise Breakdown (Computed with Pandas)", font=FONT_H2, bg=CARD_BG, fg=INK).pack(side="left")
    create_button(b_head, text="Print to Console", command=print_summary_console,
                  bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, padx=10, pady=4).pack(side="right")

    cols = ("meal", "cal", "protein", "carbs", "fat", "fibre")
    summary_tree = ttk.Treeview(breakdown_card, columns=cols, show="headings", height=8)
    for c in cols:
        summary_tree.heading(c, text=c.capitalize())
        summary_tree.column(c, width=110, anchor="center")
    summary_tree.pack(fill="both", expand=True)

    fin_card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=14)
    fin_card.pack(fill="x")
    tk.Label(fin_card, text="Save Day to History", font=FONT_H2, bg=CARD_BG, fg=INK).pack(anchor="w")
    create_button(fin_card, text="Save Day", command=lambda: messagebox.showinfo("Saved", f"Day {summary_date_var.get()} saved to history successfully!"),
                  bg=PRIMARY, fg="white", font=FONT_BODY_BOLD, padx=16, pady=7).pack(anchor="w", pady=(8, 0))


def refresh_summary():
    global summary_console_rows
    edate = summary_date_var.get().strip()
    df_meals = get_meals_dataframe(edate)
    totals = get_daily_nutrition_totals(df_meals)

    for w in summary_stats_box.winfo_children():
        w.destroy()

    for i, k in enumerate(["calories", "protein_g", "carbs_g", "fat_g", "fibre_g"]):
        blk = tk.Frame(summary_stats_box, bg=CARD_BG)
        blk.grid(row=0, column=i, sticky="w", padx=(0, 24))
        tk.Label(blk, text=NUTRIENT_LABEL[k].upper(), font=FONT_SMALL_BOLD, bg=CARD_BG, fg=FAINT).pack(anchor="w")
        tk.Label(blk, text=f"{format_num(totals[k])} {NUTRIENT_UNIT[k]}", font=FONT_MONO, bg=CARD_BG, fg=NUTRIENT_COLOR[k]).pack(anchor="w")

    summary_tree.delete(*summary_tree.get_children())
    summary_console_rows = []

    df_grouped = get_meal_summary_dataframe(edate)
    if not df_grouped.empty:
        for idx, r in df_grouped.iterrows():
            row = (r['meal_number'], format_num(r['calculated_calories']), format_num(r['calculated_protein']),
                   format_num(r['calculated_carbs']), format_num(r['calculated_fat']), format_num(r['calculated_fibre']))
            summary_tree.insert("", "end", values=row)
            summary_console_rows.append(row)

        total_row = ("Total", format_num(totals["calories"]), format_num(totals["protein_g"]),
                     format_num(totals["carbs_g"]), format_num(totals["fat_g"]), format_num(totals["fibre_g"]))
        summary_tree.insert("", "end", values=total_row)
        summary_console_rows.append(total_row)


def print_summary_console():
    if not summary_console_rows:
        messagebox.showinfo("Empty", "No data to print yet.")
        return
    headers = ["Meal", "Calories", "Protein", "Carbs", "Fat", "Fibre"]
    print("\n" + "=" * 55)
    print(f"NUTRITION SUMMARY FOR: {summary_date_var.get()}")
    print(tabulate(summary_console_rows, headers=headers, tablefmt="fancy_grid"))
    print("=" * 55 + "\n")
    messagebox.showinfo("Printed", "Printed summary table to console/terminal!")


# =====================================================================
# PAGE 4: ANALYTICS & VISUAL CHARTS (Matplotlib & Descriptive Stats)
# =====================================================================

def build_analytics_page(parent):
    global scope_var, metric_var, chart_type_var, analytics_date_var, stats_summary_box, chart_frame

    card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=16)
    card.pack(fill="both", expand=True)

    tk.Label(card, text="Analytics & Visual Charts", font=FONT_H2, bg=CARD_BG, fg=INK).pack(anchor="w", pady=(0, 12))

    ctrl_row = tk.Frame(card, bg=CARD_BG)
    ctrl_row.pack(fill="x", pady=(0, 12))

    # Scope Selector
    tk.Label(ctrl_row, text="Scope:", font=FONT_SMALL_BOLD, bg=CARD_BG).pack(side="left")
    scope_map_keys = ["Day-wise trend (history)", "This day's meals", "Food database distribution"]
    scope_var = tk.StringVar(value="Day-wise trend (history)")
    scope_cb = ttk.Combobox(ctrl_row, textvariable=scope_var, values=scope_map_keys, state="readonly", width=25)
    scope_cb.pack(side="left", padx=(4, 16))
    scope_cb.bind("<<ComboboxSelected>>", lambda e: refresh_analytics())

    # Nutrient Selector
    tk.Label(ctrl_row, text="Nutrient:", font=FONT_SMALL_BOLD, bg=CARD_BG).pack(side="left")
    metric_map_keys = ["Calories", "Protein", "Carbs", "Fat", "Fibre"]
    metric_var = tk.StringVar(value="Calories")
    metric_cb = ttk.Combobox(ctrl_row, textvariable=metric_var, values=metric_map_keys, state="readonly", width=12)
    metric_cb.pack(side="left", padx=(4, 16))
    metric_cb.bind("<<ComboboxSelected>>", lambda e: refresh_analytics())

    # Chart Type Selector
    tk.Label(ctrl_row, text="Chart Type:", font=FONT_SMALL_BOLD, bg=CARD_BG).pack(side="left")
    chart_type_var = tk.StringVar(value="Bar Chart")
    ctype_cb = ttk.Combobox(ctrl_row, textvariable=chart_type_var,
                            values=["Bar Chart", "Horizontal Bar (barh)", "Line Chart"],
                            state="readonly", width=18)
    ctype_cb.pack(side="left", padx=(4, 16))
    ctype_cb.bind("<<ComboboxSelected>>", lambda e: refresh_analytics())

    # Date Entry
    tk.Label(ctrl_row, text="Date:", font=FONT_SMALL_BOLD, bg=CARD_BG).pack(side="left")
    analytics_date_var = tk.StringVar(value=str(date.today()))
    ttk.Entry(ctrl_row, textvariable=analytics_date_var, width=12).pack(side="left", padx=(4, 8))

    create_button(ctrl_row, text="Update Chart", command=refresh_analytics,
                  bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="left")

    # Descriptive Statistics Summary Box (Pandas DataFrame)
    stats_summary_box = tk.Frame(card, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=14, pady=10)
    stats_summary_box.pack(fill="x", pady=(0, 12))

    # Matplotlib Canvas Container
    chart_frame = tk.Frame(card, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1)
    chart_frame.pack(fill="both", expand=True)


def refresh_analytics():
    for w in stats_summary_box.winfo_children():
        w.destroy()

    stats = get_descriptive_stats()
    if stats is None:
        empty_row = tk.Frame(stats_summary_box, bg=CARD_BG)
        empty_row.pack(fill="x")
        tk.Label(empty_row, text="ℹ️ No saved history records yet. Save daily records or load sample data.",
                 font=FONT_SMALL, bg=CARD_BG, fg=MUTED).pack(side="left")
        create_button(empty_row, text="Load 5-Day Sample Data", command=load_sample_history_action,
                      bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="right")
    else:
        top_bar = tk.Frame(stats_summary_box, bg=CARD_BG)
        top_bar.pack(fill="x", pady=(0, 8))
        tk.Label(top_bar, text="📊 Descriptive Statistics Summary (Pandas DataFrame Analysis)",
                 font=FONT_SMALL_BOLD, bg=CARD_BG, fg=PRIMARY).pack(side="left")

        create_button(top_bar, text="Print df.describe() to Console", command=print_descriptive_stats_console,
                      bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, padx=10, pady=4).pack(side="right")

        cards_row = tk.Frame(stats_summary_box, bg=CARD_BG)
        cards_row.pack(fill="x")

        stat_items = [
            ("AVERAGE DAILY CALORIES", f"{format_num(stats['avg_calories'])} kcal", PRIMARY),
            ("HIGHEST CALORIE DAY", f"{format_num(stats['max_calories'])} kcal ({stats['max_date']})", "#C85A32"),
            ("AVERAGE PROTEIN INTAKE", f"{format_num(stats['avg_protein'])} g", "#2E6B9E"),
            ("TOTAL DAYS TRACKED", f"{stats['total_days']} days", INK)
        ]

        for i, (label, val, color) in enumerate(stat_items):
            col = tk.Frame(cards_row, bg=CARD_BG)
            col.grid(row=0, column=i, sticky="w", padx=(0, 28))
            tk.Label(col, text=label, font=FONT_SMALL_BOLD, bg=CARD_BG, fg=FAINT).pack(anchor="w")
            tk.Label(col, text=val, font=FONT_MONO, bg=CARD_BG, fg=color).pack(anchor="w")

    for w in chart_frame.winfo_children():
        w.destroy()

    scope_map = {
        "Day-wise trend (history)": "day_wise",
        "This day's meals": "meal_wise",
        "Food database distribution": "food_db"
    }
    metric_map = {"Calories": "calories", "Protein": "protein_g", "Carbs": "carbs_g", "Fat": "fat_g", "Fibre": "fibre_g"}

    scope = scope_map.get(scope_var.get(), "day_wise")
    metric = metric_map.get(metric_var.get(), "calories")
    selected_type = chart_type_var.get()
    if selected_type == "Bar Chart":
        ctype = "bar"
    elif selected_type == "Horizontal Bar (barh)":
        ctype = "barh"
    else:
        ctype = "line"

    edate = analytics_date_var.get().strip()

    if scope == "meal_wise":
        fig, err = plot_meal_wise_chart(edate, metric, ctype)
    elif scope == "day_wise":
        fig, err = plot_day_wise_chart(metric, ctype)
    elif scope == "food_db":
        fig, err = plot_database_histogram(metric)
    else:
        fig, err = None, "Unknown scope"

    if fig is None:
        tk.Label(chart_frame, text=err or "No data available.", font=FONT_BODY, bg=CARD_BG, fg=MUTED).pack(expand=True, pady=40)
        return

    canvas = FigureCanvasTkAgg(fig, master=chart_frame)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)


def print_descriptive_stats_console():
    df_history = get_history_dataframe()
    if df_history.empty:
        messagebox.showinfo("Empty", "No saved records in history yet.")
        return
    stats_cols = ['calculated_calories', 'calculated_protein', 'calculated_carbs', 'calculated_fat', 'calculated_fibre']
    df_stats = df_history[stats_cols].rename(columns={
        'calculated_calories': 'Calories',
        'calculated_protein': 'Protein',
        'calculated_carbs': 'Carbs',
        'calculated_fat': 'Fat',
        'calculated_fibre': 'Fibre'
    })
    desc = df_stats.describe().round(2)
    print("\n" + "=" * 55)
    print("PANDAS DESCRIPTIVE STATISTICS SUMMARY (df.describe()):")
    print(desc)
    print("=" * 55 + "\n")
    messagebox.showinfo("Printed", "Printed complete df.describe() statistics table to console/terminal!")


def load_sample_history_action():
    insert_sample_history_records()
    messagebox.showinfo("Sample Data Loaded", "Loaded 5 days of sample nutrition data into database!")
    refresh_analytics()


# =====================================================================
# PAGE 5: FOOD DATABASE EXPLORER (With CSV Import/Export)
# =====================================================================

def build_food_db_page(parent):
    global db_q_var, db_cat_var, db_cat_cb, food_tree

    card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=16)
    card.pack(fill="both", expand=True)

    h_row = tk.Frame(card, bg=CARD_BG)
    h_row.pack(fill="x", pady=(0, 12))
    tk.Label(h_row, text="Food Database Explorer", font=FONT_H2, bg=CARD_BG, fg=INK).pack(side="left")

    btn_grp = tk.Frame(h_row, bg=CARD_BG)
    btn_grp.pack(side="right")

    # CSV Import / Export buttons for food items
    create_button(btn_grp, text="Export to CSV", command=export_foods_csv,
                  bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="left", padx=4)

    def import_foods_action():
        if import_foods_from_csv():
            refresh_food_db()

    create_button(btn_grp, text="Import CSV", command=import_foods_action,
                  bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="left", padx=4)

    create_button(btn_grp, text="+ Add Custom Food", command=lambda: open_custom_food_dialog(context="db"),
                  bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="left", padx=4)

    f_row = tk.Frame(card, bg=CARD_BG)
    f_row.pack(fill="x", pady=(0, 10))

    tk.Label(f_row, text="Search:", font=FONT_SMALL_BOLD, bg=CARD_BG).pack(side="left")
    db_q_var = tk.StringVar()
    ttk.Entry(f_row, textvariable=db_q_var, width=18).pack(side="left", padx=(4, 16))
    db_q_var.trace_add("write", lambda *args: refresh_food_db())

    tk.Label(f_row, text="Category:", font=FONT_SMALL_BOLD, bg=CARD_BG).pack(side="left")
    db_cat_var = tk.StringVar(value="All categories")
    db_cat_cb = ttk.Combobox(f_row, textvariable=db_cat_var, state="readonly", width=18)
    db_cat_cb.pack(side="left", padx=(4, 16))
    db_cat_cb.bind("<<ComboboxSelected>>", lambda e: refresh_food_db())

    cols = ("food", "category", "serving", "cal", "protein", "carbs", "fat", "fibre")
    food_tree = ttk.Treeview(card, columns=cols, show="headings", height=16)
    headings = {
        "food": "Food Name", "category": "Category", "serving": "Serving", "cal": "Calories",
        "protein": "Protein", "carbs": "Carbs", "fat": "Fat", "fibre": "Fibre"
    }
    for c in cols:
        food_tree.heading(c, text=headings[c])
        anchor = "w" if c in ("food", "category") else "center"
        food_tree.column(c, width=120, anchor=anchor)
    food_tree.pack(fill="both", expand=True)


def refresh_food_db():
    df_all = get_foods_dataframe()
    if not db_cat_cb["values"] and not df_all.empty:
        categories = sorted(df_all["category"].unique().tolist())
        db_cat_cb["values"] = ["All categories"] + categories

    q = db_q_var.get().strip()
    cat = db_cat_var.get()
    df_filtered = get_foods_dataframe(search_query=q, category=cat)

    food_tree.delete(*food_tree.get_children())
    for idx, f in df_filtered.iterrows():
        serving_text = f"1 {f['serving_type']} ({format_num(f['serving_weight_g'])}g)"
        food_tree.insert("", "end", values=(
            f["food_name"], f["category"], serving_text, format_num(f["calories"]),
            format_num(f["protein_g"]), format_num(f["carbs_g"]), format_num(f["fat_g"]), format_num(f["fibre_g"])
        ))


# =====================================================================
# PAGE 6: HISTORY (With Day-wise CSV Export & Import)
# =====================================================================

def build_history_page(parent):
    global hist_tree

    card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=20, pady=16)
    card.pack(fill="both", expand=True)

    h_row = tk.Frame(card, bg=CARD_BG)
    h_row.pack(fill="x", pady=(0, 10))
    tk.Label(h_row, text="Saved Days History", font=FONT_H2, bg=CARD_BG, fg=INK).pack(side="left")

    btn_grp = tk.Frame(h_row, bg=CARD_BG)
    btn_grp.pack(side="right")

    create_button(btn_grp, text="Export History to CSV", command=export_history_csv,
                  bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="left", padx=4)

    def import_meals_action():
        if import_meals_from_csv():
            refresh_history()

    create_button(btn_grp, text="Import Meals CSV", command=import_meals_action,
                  bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="left", padx=4)

    create_button(btn_grp, text="Load 5-Day Sample Data", command=load_sample_history_action,
                  bg=PRIMARY, fg="white", font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="left", padx=4)

    cols = ("date", "cal", "protein", "meals")
    hist_tree = ttk.Treeview(card, columns=cols, show="headings", height=12)
    hist_tree.heading("date", text="Date")
    hist_tree.heading("cal", text="Total Calories")
    hist_tree.heading("protein", text="Total Protein (g)")
    hist_tree.heading("meals", text="Meals Count")
    for c in cols:
        hist_tree.column(c, width=140, anchor="center")
    hist_tree.pack(fill="both", expand=True)


def refresh_history():
    df_hist = get_history_dataframe()
    hist_tree.delete(*hist_tree.get_children())
    if not df_hist.empty:
        for idx, d in df_hist.iterrows():
            hist_tree.insert("", "end", values=(
                str(d["entry_date"]), format_num(d["calculated_calories"]),
                format_num(d["calculated_protein"]), d["meal_count"]
            ))


# =====================================================================
# PAGE 7: PROFILE & ONBOARDING
# =====================================================================

def build_profile_page(parent):
    global prof_info_box

    card = tk.Frame(parent, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=24, pady=20)
    card.pack(fill="x")

    h_row = tk.Frame(card, bg=CARD_BG)
    h_row.pack(fill="x", pady=(0, 16))
    tk.Label(h_row, text="User Profile", font=FONT_H2, bg=CARD_BG, fg=INK).pack(side="left")
    create_button(h_row, text="Edit Profile", command=lambda: show_onboarding(is_edit=True),
                  bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, padx=12, pady=4).pack(side="right")

    prof_info_box = tk.Frame(card, bg=CARD_BG)
    prof_info_box.pack(fill="x")


def refresh_profile():
    global current_profile
    current_profile = get_active_profile()
    for w in prof_info_box.winfo_children():
        w.destroy()

    if not current_profile:
        tk.Label(prof_info_box, text="No profile set up yet. Click 'Edit Profile' to enter your details.",
                 font=FONT_BODY, bg=CARD_BG, fg=MUTED).pack(anchor="w", pady=10)
        return

    p = current_profile
    height_cm = p.get("height_cm", p.get("height_value", 0))
    fields = [
        ("Age", f"{p.get('age', '--')} years"),
        ("Height", f"{format_num(height_cm)} cm"),
        ("Weight", f"{format_num(p.get('weight_kg', 0))} kg"),
        ("BMI", f"{format_num(p.get('bmi', 0))}"),
        ("BMI Category", str(p.get("bmi_category", "--"))),
    ]
    for idx, (lbl, val) in enumerate(fields):
        b = tk.Frame(prof_info_box, bg=CARD_BG)
        b.grid(row=idx // 2, column=idx % 2, sticky="w", padx=(0, 40), pady=10)
        tk.Label(b, text=lbl.upper(), font=FONT_SMALL_BOLD, bg=CARD_BG, fg=FAINT).pack(anchor="w")
        tk.Label(b, text=val, font=FONT_MONO, bg=CARD_BG, fg=INK).pack(anchor="w")


def show_onboarding(is_edit=False):
    """Displays profile setup form on first launch or when editing profile."""
    global onboarding_win, age_var, height_var, weight_var, is_editing_profile

    is_editing_profile = is_edit
    if container is not None:
        container.pack_forget()

    onboarding_win = tk.Frame(root, bg=BG)
    onboarding_win.pack(fill="both", expand=True)

    card = tk.Frame(onboarding_win, bg=CARD_BG, highlightbackground=BORDER, highlightthickness=1, padx=36, pady=32)
    card.place(relx=0.5, rely=0.5, anchor="center")

    tk.Label(card, text="NUTRITION TRACKER", font=FONT_SMALL_BOLD, bg=CARD_BG, fg=PRIMARY).pack(anchor="w")
    heading = "Edit Your Profile" if is_edit else "Let's Set Up Your Profile"
    tk.Label(card, text=heading, font=FONT_TITLE, bg=CARD_BG, fg=INK).pack(anchor="w", pady=(4, 2))
    tk.Label(card, text="Enter your details to calculate your BMI and personalize tracking.",
             font=FONT_BODY, bg=CARD_BG, fg=MUTED).pack(anchor="w", pady=(0, 16))

    age_val = ""
    height_val = ""
    weight_val = ""
    if current_profile:
        age_val = str(current_profile.get("age", ""))
        height_val = str(current_profile.get("height_cm", current_profile.get("height_value", "")))
        weight_val = str(current_profile.get("weight_kg", ""))

    age_var = tk.StringVar(value=age_val)
    tk.Label(card, text="Age", font=FONT_SMALL_BOLD, bg=CARD_BG, fg=MUTED).pack(anchor="w")
    ttk.Entry(card, textvariable=age_var, width=30).pack(fill="x", pady=(2, 10))

    height_var = tk.StringVar(value=height_val)
    tk.Label(card, text="Height (cm)", font=FONT_SMALL_BOLD, bg=CARD_BG, fg=MUTED).pack(anchor="w")
    ttk.Entry(card, textvariable=height_var, width=30).pack(fill="x", pady=(2, 10))

    weight_var = tk.StringVar(value=weight_val)
    tk.Label(card, text="Weight (kg)", font=FONT_SMALL_BOLD, bg=CARD_BG, fg=MUTED).pack(anchor="w")
    ttk.Entry(card, textvariable=weight_var, width=30).pack(fill="x", pady=(2, 16))

    create_button(card, text="Calculate BMI & Continue", command=save_profile_action,
                  bg=PRIMARY, fg="white", font=FONT_BODY_BOLD, pady=8).pack(fill="x")

    if is_edit:
        create_button(card, text="Cancel", command=cancel_profile_edit,
                      bg=CARD_BG, fg=INK, font=FONT_SMALL_BOLD, pady=6).pack(fill="x", pady=(8, 0))


def cancel_profile_edit():
    global onboarding_win
    if onboarding_win:
        onboarding_win.destroy()
    if container is not None:
        container.pack(fill="both", expand=True)
        show_page("profile")


def save_profile_action():
    global current_profile, onboarding_win
    try:
        age = int(age_var.get().strip())
        height_cm = float(height_var.get().strip())
        weight_kg = float(weight_var.get().strip())
        if age <= 0 or height_cm <= 0 or weight_kg <= 0:
            raise ValueError
    except Exception:
        messagebox.showerror("Invalid Input", "Please enter valid positive numbers for age, height, and weight.")
        return

    bmi = calculate_bmi(weight_kg, height_cm)
    category = get_bmi_category(bmi)

    save_user_profile(age, height_cm, weight_kg, bmi, category)
    current_profile = get_active_profile()

    if onboarding_win:
        onboarding_win.destroy()

    if not container:
        build_main_gui()
    else:
        container.pack(fill="both", expand=True)
        refresh_profile()
        if is_editing_profile:
            show_page("profile")
        else:
            show_page("dashboard")


# =====================================================================
# CUSTOM FOOD POPUP DIALOG
# =====================================================================

def open_custom_food_dialog(context="meal"):
    win = tk.Toplevel(root)
    win.title("Add Custom Food")
    win.geometry("380x480")
    win.configure(bg=CARD_BG)
    win.transient(root)
    win.grab_set()

    form = tk.Frame(win, bg=CARD_BG, padx=20, pady=20)
    form.pack(fill="both", expand=True)

    tk.Label(form, text="Add Custom Food", font=FONT_H2, bg=CARD_BG, fg=INK).pack(anchor="w", pady=(0, 10))

    fields = [
        ("Food Name:", "name"), ("Category:", "cat"), ("Serving Type (e.g. bowl):", "stype"),
        ("Serving Weight (g):", "weight"), ("Calories (kcal):", "cal"), ("Protein (g):", "pro"),
        ("Carbohydrates (g):", "carbs"), ("Fat (g):", "fat"), ("Fibre (g):", "fibre")
    ]
    vars_dict = {}
    for lbl_text, key in fields:
        tk.Label(form, text=lbl_text, font=FONT_SMALL_BOLD, bg=CARD_BG, fg=MUTED).pack(anchor="w")
        v = tk.StringVar()
        ttk.Entry(form, textvariable=v).pack(fill="x", pady=(1, 4))
        vars_dict[key] = v

    def save_custom():
        try:
            name = vars_dict["name"].get().strip()
            cat = vars_dict["cat"].get().strip() or "Custom"
            stype = vars_dict["stype"].get().strip() or "serving"
            weight = float(vars_dict["weight"].get())
            cal = float(vars_dict["cal"].get())
            pro = float(vars_dict["pro"].get())
            carbs = float(vars_dict["carbs"].get() or 0)
            fat = float(vars_dict["fat"].get() or 0)
            fibre = float(vars_dict["fibre"].get() or 0)
            if not name or weight <= 0:
                raise ValueError
        except Exception:
            messagebox.showerror("Error", "Please fill in valid numbers for weight, calories, and nutrients.")
            return

        add_custom_food_record(name, cat, stype, weight, cal, pro, carbs, fat, fibre)
        messagebox.showinfo("Success", f"{name} added to database!")
        win.destroy()
        if context == "db":
            refresh_food_db()

    create_button(form, text="Save Food", command=save_custom,
                  bg=PRIMARY, fg="white", font=FONT_BODY_BOLD, pady=7).pack(fill="x", pady=(10, 0))


# =====================================================================
# MAIN APPLICATION SHELL & SIDEBAR NAVIGATION
# =====================================================================

def build_main_gui():
    global container, topbar_title, pages, nav_buttons
    global sidebar_profile_box, lbl_prof_heading, sidebar_bmi_label, sidebar_history_frame

    container = tk.Frame(root, bg=BG)
    container.pack(fill="both", expand=True)

    # 1. Left Sidebar
    sidebar = tk.Frame(container, bg=SIDEBAR_BG, width=220)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)

    # Bottom-Left Profile Card (Clickable to open Profile page)
    sidebar_profile_box = tk.Frame(sidebar, bg=SIDEBAR_BG, cursor="hand2",
                                   highlightbackground="#24382D", highlightthickness=1)
    sidebar_profile_box.pack(side="bottom", fill="x", padx=10, pady=(10, 16))

    lbl_prof_heading = tk.Label(sidebar_profile_box, text="Your Profile", font=("Segoe UI", 10, "bold"),
                                bg=SIDEBAR_BG, fg="white", anchor="w", cursor="hand2")
    lbl_prof_heading.pack(fill="x", padx=12, pady=(10, 2))

    sidebar_bmi_label = tk.Label(sidebar_profile_box, text="BMI --", font=("Segoe UI", 9, "bold"),
                                 bg=SIDEBAR_BG, fg="#A8BDB1", anchor="w", cursor="hand2")
    sidebar_bmi_label.pack(fill="x", padx=12, pady=(0, 10))

    def on_prof_hover_enter(e=None):
        if current_active_page != "profile":
            sidebar_profile_box.config(bg=SIDEBAR_ACTIVE)
            lbl_prof_heading.config(bg=SIDEBAR_ACTIVE)
            sidebar_bmi_label.config(bg=SIDEBAR_ACTIVE)

    def on_prof_hover_leave(e=None):
        if current_active_page != "profile":
            sidebar_profile_box.config(bg=SIDEBAR_BG)
            lbl_prof_heading.config(bg=SIDEBAR_BG)
            sidebar_bmi_label.config(bg=SIDEBAR_BG)

    for w in (sidebar_profile_box, lbl_prof_heading, sidebar_bmi_label):
        w.bind("<Button-1>", lambda e: show_page("profile"))
        w.bind("<Enter>", on_prof_hover_enter)
        w.bind("<Leave>", on_prof_hover_leave)

    brand = tk.Frame(sidebar, bg=SIDEBAR_BG)
    brand.pack(fill="x", padx=18, pady=(20, 16))
    tk.Label(brand, text="NutriTrack", font=("Segoe UI", 16, "bold"), bg=SIDEBAR_BG, fg="white").pack(anchor="w")

    nav_box = tk.Frame(sidebar, bg=SIDEBAR_BG)
    nav_box.pack(fill="x", padx=10)

    nav_items = [
        ("dashboard", "Dashboard"),
        ("add-meal", "Add Meal"),
        ("summary", "Nutrition Summary"),
        ("analytics", "Analytics"),
        ("food-db", "Food Database"),
        ("history", "History")
    ]

    for code, label in nav_items:
        lbl = tk.Label(nav_box, text=f"  {label}", font=("Segoe UI", 10, "bold"),
                       bg=SIDEBAR_BG, fg=SIDEBAR_TEXT, anchor="w",
                       padx=8, pady=9, cursor="hand2")
        lbl.pack(fill="x", pady=2)
        lbl.bind("<Button-1>", lambda e, c=code: show_page(c))
        lbl.bind("<Enter>", lambda e, w=lbl, c=code: (w.config(bg=SIDEBAR_ACTIVE) if current_active_page != c else None))
        lbl.bind("<Leave>", lambda e, w=lbl, c=code: (w.config(bg=SIDEBAR_BG) if current_active_page != c else None))
        nav_buttons[code] = lbl

    # Mini Recent Days section in sidebar
    hist_title = tk.Label(sidebar, text="RECENT DAYS", font=("Segoe UI", 8, "bold"),
                          bg=SIDEBAR_BG, fg="#7E9689", anchor="w")
    hist_title.pack(fill="x", padx=18, pady=(20, 6))

    sidebar_history_frame = tk.Frame(sidebar, bg=SIDEBAR_BG)
    sidebar_history_frame.pack(fill="x", padx=10)

    # 2. Right Main Area
    main_area = tk.Frame(container, bg=BG)
    main_area.pack(side="left", fill="both", expand=True)

    topbar = tk.Frame(main_area, bg=BG)
    topbar.pack(fill="x", padx=28, pady=(20, 10))
    topbar_title = tk.Label(topbar, text="Your Nutrition Dashboard", font=FONT_TITLE, bg=BG, fg=INK)
    topbar_title.pack(side="left")

    today_str = date.today().strftime("%A, %d %B %Y")
    tk.Label(topbar, text=today_str, font=FONT_BODY_BOLD, bg=CARD_BG,
             fg=MUTED, padx=12, pady=6, highlightbackground=BORDER, highlightthickness=1).pack(side="right")

    # 3. Stacked Page Container
    pages_box = tk.Frame(main_area, bg=BG)
    pages_box.pack(fill="both", expand=True, padx=28, pady=(0, 20))
    pages_box.grid_rowconfigure(0, weight=1)
    pages_box.grid_columnconfigure(0, weight=1)

    page_constructors = [
        ("dashboard", build_dashboard_page),
        ("add-meal", build_add_meal_page),
        ("summary", build_summary_page),
        ("analytics", build_analytics_page),
        ("food-db", build_food_db_page),
        ("history", build_history_page),
        ("profile", build_profile_page),
    ]

    for name, func in page_constructors:
        f = tk.Frame(pages_box, bg=BG)
        f.grid(row=0, column=0, sticky="nsew")
        func(f)
        pages[name] = f

    show_page("dashboard")


# =====================================================================
# PROGRAM ENTRY POINT
# =====================================================================

def main():
    global root, current_profile

    root = tk.Tk()
    root.title("Nutrition Tracker & Diet Analysis")
    root.geometry("1100x700")
    root.minsize(980, 620)
    root.configure(bg=BG)

    # Initialize Database
    try:
        init_database()
    except Exception as e:
        messagebox.showerror("Database Connection Error", f"Could not connect to MySQL:\n{e}")

    current_profile = get_active_profile()

    if current_profile:
        build_main_gui()
    else:
        show_onboarding()

    root.mainloop()


if __name__ == "__main__":
    main()
