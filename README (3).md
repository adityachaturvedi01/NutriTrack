# NutriTrack — Nutrition Tracker & Diet Analysis System 🥗📊

A desktop-based **Nutrition Tracking & Diet Analysis Application**. Built using **Python, Pandas, Matplotlib, MySQL, and Tkinter**, this project demonstrates end-to-end data handling, relational database connectivity, statistical analysis, and interactive data visualization.

---

## 📌 GitHub Repository Description (For Repo 'About' Section)
> **NutriTrack: A full-stack Python & MySQL Nutrition Tracker and Diet Analysis System, featuring Pandas DataFrames, CSV Import/Export, and Matplotlib charts.**


---

## ✨ Key Features
* **User Onboarding & BMI Calculator:** Captures user age, height, and weight to compute **BMI** and classify health status (`Underweight`, `Normal range`, `Overweight`, `Obesity range`).
* **Pre-loaded Indian Food Composition Database:** Comes pre-populated with **80+ Indian dishes** across categories (*Vegetables, Fruits, Bread & Roti, Dal & Pulses, Rice Dishes, Paneer Dishes, Breakfast, Snacks, Dairy, Eggs, Non-Veg, Beverages*) along with Calories, Protein, Carbs, Fat, and Fibre values.
* **Smart Meal Logger (`Add Meal`):** Real-time Pandas-powered food search, custom serving quantity calculation, custom food creation, and meal-wise tracking (`Meal 1` to `Meal 6`).
* **Nutrition Summary & Console Reports:** Displays daily macro totals, meal-wise breakdowns, and formatted terminal tables using `tabulate`.
* **Interactive Analytics & Charts (`Analytics`):**
  * View **Day-wise Trends**, **Single-Day Meal Breakdowns**, or **Food Database Distributions**.
  * Switch dynamically between **Bar**, **Horizontal Bar**, and **Line** charts for Calories, Protein, Carbs, Fat, or Fibre.
  * Includes a one-click **5-Day Sample History Loader** for instant testing and viva demonstrations.
* **CSV Import & Export (`Food Database` & `History`):** Export daily meals, complete history, or the food database to `.csv`, and bulk-import new foods or meal logs from `.csv` files.
* **Rule-Based Dietary Insights:** Automatically evaluates daily protein, fibre, and calorie intake to provide actionable nutrition tips on the Dashboard.

---

## 🗄️ MySQL Database Schema
The application automatically initializes the `nutrition_tracker` database with three relational tables:
1. **`user_profile`**: Stores `user_id`, `age`, `height_cm`, `weight_kg`, `bmi`, `bmi_category`, and `is_active`.
2. **`food_items`**: Stores `food_id`, `food_name`, `category`, `serving_type`, `serving_weight_g`, `calories`, `protein_g`, `carbs_g`, `fat_g`, `fibre_g`, and `sugar_g`.
3. **`meal_records`**: Stores `record_id`, `entry_date`, `meal_number`, `food_name`, `quantity`, `quantity_unit`, and calculated macronutrients.

---

## 🛠️ Tech Stack & Libraries Used
* **Language:** Python 3.x
* **Data Analysis:** `pandas`
* **Data Visualization:** `matplotlib`
* **Database & Connector:** MySQL Server, `mysql-connector-python`
* **GUI & Formatting:** `tkinter` (Procedural GUI), `tabulate`

---

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Install required Python libraries:**
   ```bash
   pip install pandas matplotlib mysql-connector-python tabulate
   ```

3. **Ensure MySQL Server is running:**
   * Make sure MySQL is active on `localhost` (the app automatically creates the `nutrition_tracker` database and tables on first launch, or prompts for your MySQL `root` password if required).

4. **Run the application:**
   ```bash
   python nutrition_tracker_kkv5r-.py
   ```
   *(Rename the script to `nutritrack.py` or `main.py` if preferred)*

---

## 📂 Project Structure
```text
├── nutrition_tracker_kkv5r-.py   # Main procedural Python application (GUI + Pandas + SQL + Matplotlib)
└── README.md                     # Project documentation
```
