    # Asset Management System
## Class 12 IP Project

---

## 📋 Project Description

The **Asset Management System** is a comprehensive database application developed using Python and MySQL. This system helps organizations manage their assets (laptops, printers, monitors, etc.) and track which assets are assigned to which clients/employees.

### Key Features:
- Add, edit, delete, and search clients
- Add, edit, delete, and search assets
- Assign assets to clients and track assignments
- Return assets back to inventory
- View complete activity logs
- Real-time status tracking (Available/Assigned)
- Input validation for phone numbers and emails
- User-friendly menu-driven interface

---

## 🗄️ Database Structure

### Table 1: `clients`
Stores information about employees/clients who receive assets.

| Column | Type | Description |
|--------|------|-------------|
| id | INT (Primary Key) | Auto-incrementing client ID |
| name | VARCHAR(200) | Client's full name |
| number | VARCHAR(20) | Contact phone number |
| address | VARCHAR(255) | Client's address |
| category | VARCHAR(100) | Department/category |
| asset | VARCHAR(255) | Currently assigned asset |
| gmail | VARCHAR(255) | Email address |
| created_at | TIMESTAMP | Record creation timestamp |

### Table 2: `assets`
Stores the organization's asset inventory.

| Column | Type | Description |
|--------|------|-------------|
| asset_id | INT (Primary Key) | Auto-incrementing asset ID |
| asset_name | VARCHAR(200) | Asset name/model |
| asset_category | VARCHAR(100) | Type of asset (Laptop, Printer, etc.) |
| asset_value | INT | Asset value in rupees |
| asset_status | VARCHAR(50) | Current status (Available/Assigned) |

### Table 3: `logs`
Tracks all asset assignment and return activities.

| Column | Type | Description |
|--------|------|-------------|
| log_id | INT (Primary Key) | Auto-incrementing log ID |
| client_id | INT (Foreign Key) | References clients(id) |
| asset_id | INT (Foreign Key) | References assets(asset_id) |
| action | VARCHAR(50) | Action performed (Assigned/Returned) |
| action_date | DATE | Date of action |

**Note:** Foreign keys ensure data integrity with CASCADE delete.

---

## 🚀 Installation Instructions

### Step 1: Install MySQL
Ensure MySQL Server is installed on your system. You can download it from:
- [MySQL Official Website](https://dev.mysql.com/downloads/mysql/)

### Step 2: Import Database
1. Open **MySQL Workbench** or MySQL Command Line
2. Open the `database_setup.sql` file
3. Execute the entire script (this will create the database and insert sample data)
4. Verify tables are created:
   ```sql
   USE asset_management;
   SHOW TABLES;
   ```

### Step 3: Install Python MySQL Connector
Open your terminal/command prompt and run:
```bash
pip install mysql-connector-python
```

### Step 4: Configure Database Credentials
Open `main.py` and update the database connection details (lines 14-20):
```python
def get_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',           # Change to your MySQL username
        password='your_password',  # Change to your MySQL password
        database='asset_management'
    )
    return conn
```

### Step 5: Run the Program
Navigate to the project directory and run:
```bash
python main.py
```

---

## 📖 Menu Features Explanation

### 1. Add New Client
- Allows you to register a new client/employee
- Validates phone number (must be 10 digits)
- Validates email format (must contain @ and .)
- Auto-generates unique client ID
- **Sample Input:** Name: Rahul Sharma, Phone: 9876543220, Email: rahul@company.com

### 2. Add New Asset
- Adds a new asset to inventory
- Records asset name, category, value, and initial status
- Default status is "Available"
- **Sample Input:** Asset: Dell Latitude 7420, Category: Laptop, Value: 65000

### 3. Edit Client Details
- Modify existing client information
- Shows current values before editing
- Press Enter to keep existing value
- **Use Case:** Update phone number or email when client changes contact info

### 4. Edit Asset Details
- Update asset information like name, category, value, or status
- Useful for updating asset values or correcting entries
- **Use Case:** Change asset value due to depreciation

### 5. Delete Client
- Permanently removes a client from database
- Requires confirmation before deletion
- Automatically deletes associated log entries (CASCADE)
- **Warning:** This action cannot be undone

### 6. Delete Asset
- Removes an asset from inventory
- Asks for confirmation before deletion
- Removes associated log entries automatically
- **Use Case:** Asset is damaged beyond repair or disposed

### 7. Search Clients
Provides 4 search options:
- **By Name:** Find clients by partial name match
- **By Category:** List all clients in a department
- **By ID:** Retrieve specific client details
- **By Asset:** Find who has a specific asset

**Sample Search:** Search by category "IT Department" shows all IT staff

### 8. Search Assets
Provides 3 search options:
- **By Name:** Find assets by partial name match
- **By Category:** List all laptops, printers, etc.
- **By Status:** Show all Available or Assigned assets

**Sample Search:** Search by status "Available" shows unassigned assets

### 9. Assign Asset to Client
- Links an available asset to a client
- Changes asset status from "Available" to "Assigned"
- Updates client's asset field
- Creates a log entry with date
- **Validation:** Cannot assign already-assigned assets

**Sample Workflow:**
1. Enter Client ID: 5
2. Enter Asset ID: 11
3. System assigns and logs the transaction

### 10. Return Asset
- Marks an assigned asset as available again
- Clears the asset from client's record
- Creates a log entry for the return
- **Use Case:** Employee returns laptop when leaving or upgrading

### 11. View All Clients
- Displays complete list of all registered clients
- Shows ID, name, phone, category, assigned asset, and email
- Formatted in easy-to-read table format
- Shows total count of clients

### 12. View All Assets
- Lists entire asset inventory
- Displays asset ID, name, category, value, and current status
- Helps in asset auditing and inventory management
- Shows total count of assets

### 13. View Activity Logs
- Displays complete history of all asset movements
- Shows who was assigned which asset and when
- Shows asset returns and dates
- Sorted by most recent activity first
- **Use Case:** Audit trail for asset tracking

### 14. Exit Program
- Safely closes the application
- Displays exit message
- All changes are already committed to database

---

## 📊 Sample Output Descriptions

### Adding a New Client:
```
--- Add New Client ---
Enter client name: Neha Kapoor
Enter phone number (10 digits): 9988776655
Enter address: 45 Sector 18, Noida
Enter category/department: Marketing
Enter assigned asset (or leave blank): 
Enter email: neha.kapoor@company.com

✓ Client 'Neha Kapoor' added successfully! (ID: 11)
```

### Assigning an Asset:
```
--- Assign Asset to Client ---
Enter Client ID: 11
Enter Asset ID to assign: 11

✓ Asset 'Logitech MX Master 3' assigned to 'Neha Kapoor' successfully!
```

### Viewing All Assets (Sample Table):
```
========================================================
Asset ID    Asset Name          Category    Value (₹)   Status
========================================================
1           Dell Latitude 5520  Laptop      55000       Assigned
2           HP LaserJet Pro     Printer     18000       Assigned
11          Logitech MX Master  Mouse       8000        Available
========================================================
```

### Search Results:
```
--- Search Clients ---
Search by Category: IT Department

--- Search Results (3 found) ---
ID      Name              Phone          Category          Asset              Email
===================================================================================
1       Rajesh Kumar      9876543210     IT Department     Dell Laptop        rajesh@company.com
5       Vikram Singh      9876543214     IT Department     Lenovo Laptop      vikram@company.com
9       Rohit Verma       9876543218     IT Department     Dell Monitor       rohit@company.com
```

---

## 🛠️ Technical Implementation Details

### Technologies Used:
- **Programming Language:** Python 3.x
- **Database:** MySQL 8.0+
- **Connector:** mysql-connector-python

### Key Programming Concepts:
- **Functions:** Modular code with separate functions for each feature
- **Parameterized Queries:** Prevents SQL injection attacks
- **Exception Handling:** try-except blocks for error management
- **Transaction Management:** commit() and rollback() for data integrity
- **Input Validation:** Custom functions for phone and email validation
- **Foreign Keys:** Maintains referential integrity between tables

### Code Structure:
- Database connection configuration
- Validation functions
- Display/formatting functions
- Feature implementation functions (13 features)
- Main menu and program loop

---

## 📝 Important Notes for Students

1. **Before Running:** Always update MySQL username and password in `main.py`
2. **Database:** Ensure `asset_management` database is created using the SQL file
3. **Sample Data:** The SQL file includes 10 sample clients and 12 assets for testing
4. **Error Handling:** The program handles most common errors gracefully
5. **Data Validation:** Phone numbers must be exactly 10 digits, emails must contain @ and .
6. **Foreign Keys:** Deleting a client or asset automatically removes associated logs

---

## 🎯 Project Suitability for Class 12 IP

This project fully meets CBSE Class 12 Informatics Practices requirements:

✅ Uses Python programming language  
✅ Implements MySQL database connectivity  
✅ Demonstrates CRUD operations (Create, Read, Update, Delete)  
✅ Uses parameterized queries for security  
✅ Implements transaction management  
✅ Includes data validation  
✅ Menu-driven user interface  
✅ Well-commented code for understanding  
✅ Practical real-world application  
✅ Demonstrates all required SQL concepts  

---

## 📞 Support & Troubleshooting

### Common Issues:

**1. "Failed to connect to database"**
- Check if MySQL service is running
- Verify username and password in `main.py`
- Ensure database `asset_management` exists

**2. "Module not found: mysql.connector"**
- Run: `pip install mysql-connector-python`

**3. "Foreign key constraint fails"**
- Ensure both client and asset exist before assigning
- Check if IDs are correct

**4. "Invalid phone number"**
- Phone number must be exactly 10 digits
- Do not include spaces or special characters

---

## 👨‍💻 Project Created By
**Class 12 Informatics Practices Student**  
Academic Year: 2024-25  

---

## 📄 License
This project is created for educational purposes as part of CBSE Class 12 IP curriculum.

---

**End of Documentation**