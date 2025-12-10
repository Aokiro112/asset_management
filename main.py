# ========================================
# Asset Management System - Main Program
# Class 12 IP Project
# ========================================

import mysql.connector
from datetime import date

# ========================================
# DATABASE CONNECTION CONFIGURATION
# Update these values according to your MySQL setup
# ========================================
def get_connection():
    """Establishes and returns database connection"""
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',           # Change to your MySQL username
            password='aokiro',           # Change to your MySQL password
            database='asset_management'
        )
        return conn
    except mysql.connector.Error as err:
        print(f"Error connecting to database: {err}")
        return None

# ========================================
# VALIDATION FUNCTIONS
# ========================================
def validate_phone(number):
    """Validates phone number format"""
    if len(number) == 10 and number.isdigit():
        return True
    return False

def validate_email(email):
    """Validates email format"""
    if '@' in email and '.' in email:
        return True
    return False

# ========================================
# DISPLAY FUNCTIONS
# ========================================
def display_table_header(columns):
    """Displays formatted table header"""
    print("=" * 120)
    for col in columns:
        print(f"{col:20}", end="")
    print("\n" + "=" * 120)

def display_clients(clients):
    """Displays clients in table format"""
    if not clients:
        print("\nNo clients found!")
        return
    
    display_table_header(['ID', 'Name', 'Phone', 'Category', 'Asset', 'Email'])
    for client in clients:
        print(f"{str(client[0]):20}{client[1]:20}{client[2]:20}{client[4]:20}{client[5]:20}{client[6]:20}")
    print("=" * 120)

def display_assets(assets):
    """Displays assets in table format"""
    if not assets:
        print("\nNo assets found!")
        return
    
    display_table_header(['Asset ID', 'Asset Name', 'Category', 'Value (₹)', 'Status'])
    for asset in assets:
        print(f"{str(asset[0]):20}{asset[1]:20}{asset[2]:20}{str(asset[3]):20}{asset[4]:20}")
    print("=" * 120)

def display_logs(logs):
    """Displays activity logs in table format"""
    if not logs:
        print("\nNo logs found!")
        return
    
    display_table_header(['Log ID', 'Client ID', 'Asset ID', 'Action', 'Date'])
    for log in logs:
        print(f"{str(log[0]):20}{str(log[1]):20}{str(log[2]):20}{log[3]:20}{str(log[4]):20}")
    print("=" * 120)

# ========================================
# FEATURE 1: ADD NEW CLIENT
# ========================================
def add_client():
    """Adds a new client to the database"""
    print("\n--- Add New Client ---")
    
    name = input("Enter client name: ").strip()
    if not name:
        print("Error: Name cannot be empty!")
        return
    
    # Validate phone number
    while True:
        number = input("Enter phone number (10 digits): ").strip()
        if validate_phone(number):
            break
        print("Error: Invalid phone number! Must be 10 digits.")
    
    address = input("Enter address: ").strip()
    category = input("Enter category/department: ").strip()
    asset = input("Enter assigned asset (or leave blank): ").strip()
    
    # Validate email
    while True:
        gmail = input("Enter email: ").strip()
        if validate_email(gmail):
            break
        print("Error: Invalid email format!")
    
    # Database insertion
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            query = """INSERT INTO clients (name, number, address, category, asset, gmail) 
                       VALUES (%s, %s, %s, %s, %s, %s)"""
            cursor.execute(query, (name, number, address, category, asset, gmail))
            conn.commit()
            print(f"\n✓ Client '{name}' added successfully! (ID: {cursor.lastrowid})")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 2: ADD NEW ASSET
# ========================================
def add_asset():
    """Adds a new asset to the inventory"""
    print("\n--- Add New Asset ---")
    
    asset_name = input("Enter asset name: ").strip()
    if not asset_name:
        print("Error: Asset name cannot be empty!")
        return
    
    asset_category = input("Enter asset category (Laptop/Desktop/Printer/etc.): ").strip()
    
    # Validate asset value
    while True:
        try:
            asset_value = int(input("Enter asset value (₹): "))
            if asset_value > 0:
                break
            print("Error: Value must be positive!")
        except ValueError:
            print("Error: Please enter a valid number!")
    
    asset_status = input("Enter status (Available/Assigned) [Default: Available]: ").strip()
    if not asset_status:
        asset_status = "Available"
    
    # Database insertion
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            query = """INSERT INTO assets (asset_name, asset_category, asset_value, asset_status) 
                       VALUES (%s, %s, %s, %s)"""
            cursor.execute(query, (asset_name, asset_category, asset_value, asset_status))
            conn.commit()
            print(f"\n✓ Asset '{asset_name}' added successfully! (ID: {cursor.lastrowid})")
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 3: EDIT CLIENT DETAILS
# ========================================
def edit_client():
    """Modifies existing client information"""
    print("\n--- Edit Client Details ---")
    
    try:
        client_id = int(input("Enter Client ID to edit: "))
    except ValueError:
        print("Error: Invalid ID!")
        return
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            
            # Check if client exists
            cursor.execute("SELECT * FROM clients WHERE id = %s", (client_id,))
            client = cursor.fetchone()
            
            if not client:
                print(f"Error: No client found with ID {client_id}")
                return
            
            print(f"\nCurrent Details: {client[1]} | {client[2]} | {client[4]}")
            print("\nLeave blank to keep current value")
            
            name = input(f"Enter new name [{client[1]}]: ").strip() or client[1]
            number = input(f"Enter new phone [{client[2]}]: ").strip() or client[2]
            address = input(f"Enter new address [{client[3]}]: ").strip() or client[3]
            category = input(f"Enter new category [{client[4]}]: ").strip() or client[4]
            asset = input(f"Enter new asset [{client[5]}]: ").strip() or client[5]
            gmail = input(f"Enter new email [{client[6]}]: ").strip() or client[6]
            
            query = """UPDATE clients SET name=%s, number=%s, address=%s, 
                       category=%s, asset=%s, gmail=%s WHERE id=%s"""
            cursor.execute(query, (name, number, address, category, asset, gmail, client_id))
            conn.commit()
            print(f"\n✓ Client ID {client_id} updated successfully!")
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 4: EDIT ASSET DETAILS
# ========================================
def edit_asset():
    """Modifies existing asset information"""
    print("\n--- Edit Asset Details ---")
    
    try:
        asset_id = int(input("Enter Asset ID to edit: "))
    except ValueError:
        print("Error: Invalid ID!")
        return
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            
            # Check if asset exists
            cursor.execute("SELECT * FROM assets WHERE asset_id = %s", (asset_id,))
            asset = cursor.fetchone()
            
            if not asset:
                print(f"Error: No asset found with ID {asset_id}")
                return
            
            print(f"\nCurrent Details: {asset[1]} | {asset[2]} | ₹{asset[3]} | {asset[4]}")
            print("\nLeave blank to keep current value")
            
            name = input(f"Enter new name [{asset[1]}]: ").strip() or asset[1]
            category = input(f"Enter new category [{asset[2]}]: ").strip() or asset[2]
            value = input(f"Enter new value [{asset[3]}]: ").strip()
            value = int(value) if value else asset[3]
            status = input(f"Enter new status [{asset[4]}]: ").strip() or asset[4]
            
            query = """UPDATE assets SET asset_name=%s, asset_category=%s, 
                       asset_value=%s, asset_status=%s WHERE asset_id=%s"""
            cursor.execute(query, (name, category, value, status, asset_id))
            conn.commit()
            print(f"\n✓ Asset ID {asset_id} updated successfully!")
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 5: DELETE CLIENT / ASSET
# ========================================
def delete_client():
    """Deletes a client from database"""
    print("\n--- Delete Client ---")
    
    try:
        client_id = int(input("Enter Client ID to delete: "))
    except ValueError:
        print("Error: Invalid ID!")
        return
    
    confirm = input(f"Are you sure you want to delete Client ID {client_id}? (yes/no): ").lower()
    if confirm != 'yes':
        print("Deletion cancelled.")
        return
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM clients WHERE id = %s", (client_id,))
            
            if cursor.rowcount > 0:
                conn.commit()
                print(f"\n✓ Client ID {client_id} deleted successfully!")
            else:
                print(f"Error: No client found with ID {client_id}")
                
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

def delete_asset():
    """Deletes an asset from database"""
    print("\n--- Delete Asset ---")
    
    try:
        asset_id = int(input("Enter Asset ID to delete: "))
    except ValueError:
        print("Error: Invalid ID!")
        return
    
    confirm = input(f"Are you sure you want to delete Asset ID {asset_id}? (yes/no): ").lower()
    if confirm != 'yes':
        print("Deletion cancelled.")
        return
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM assets WHERE asset_id = %s", (asset_id,))
            
            if cursor.rowcount > 0:
                conn.commit()
                print(f"\n✓ Asset ID {asset_id} deleted successfully!")
            else:
                print(f"Error: No asset found with ID {asset_id}")
                
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 6: SEARCH CLIENTS
# ========================================
def search_clients():
    """Searches clients by various criteria"""
    print("\n--- Search Clients ---")
    print("1. Search by Name")
    print("2. Search by Category")
    print("3. Search by ID")
    print("4. Search by Asset")
    
    choice = input("Enter choice (1-4): ")
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            
            if choice == '1':
                name = input("Enter name to search: ").strip()
                query = "SELECT * FROM clients WHERE name LIKE %s"
                cursor.execute(query, (f"%{name}%",))
            elif choice == '2':
                category = input("Enter category to search: ").strip()
                query = "SELECT * FROM clients WHERE category LIKE %s"
                cursor.execute(query, (f"%{category}%",))
            elif choice == '3':
                client_id = int(input("Enter client ID: "))
                query = "SELECT * FROM clients WHERE id = %s"
                cursor.execute(query, (client_id,))
            elif choice == '4':
                asset = input("Enter asset to search: ").strip()
                query = "SELECT * FROM clients WHERE asset LIKE %s"
                cursor.execute(query, (f"%{asset}%",))
            else:
                print("Invalid choice!")
                return
            
            results = cursor.fetchall()
            print(f"\n--- Search Results ({len(results)} found) ---")
            display_clients(results)
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        except ValueError:
            print("Error: Invalid input!")
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 7: SEARCH ASSETS
# ========================================
def search_assets():
    """Searches assets by various criteria"""
    print("\n--- Search Assets ---")
    print("1. Search by Name")
    print("2. Search by Category")
    print("3. Search by Status")
    
    choice = input("Enter choice (1-3): ")
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            
            if choice == '1':
                name = input("Enter asset name to search: ").strip()
                query = "SELECT * FROM assets WHERE asset_name LIKE %s"
                cursor.execute(query, (f"%{name}%",))
            elif choice == '2':
                category = input("Enter category to search: ").strip()
                query = "SELECT * FROM assets WHERE asset_category LIKE %s"
                cursor.execute(query, (f"%{category}%",))
            elif choice == '3':
                status = input("Enter status (Available/Assigned): ").strip()
                query = "SELECT * FROM assets WHERE asset_status = %s"
                cursor.execute(query, (status,))
            else:
                print("Invalid choice!")
                return
            
            results = cursor.fetchall()
            print(f"\n--- Search Results ({len(results)} found) ---")
            display_assets(results)
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 8: ASSIGN ASSET TO CLIENT
# ========================================
def assign_asset():
    """Assigns an available asset to a client"""
    print("\n--- Assign Asset to Client ---")
    
    try:
        client_id = int(input("Enter Client ID: "))
        asset_id = int(input("Enter Asset ID to assign: "))
    except ValueError:
        print("Error: Invalid ID!")
        return
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            
            # Check if client exists
            cursor.execute("SELECT name FROM clients WHERE id = %s", (client_id,))
            client = cursor.fetchone()
            if not client:
                print(f"Error: No client found with ID {client_id}")
                return
            
            # Check if asset exists and is available
            cursor.execute("SELECT asset_name, asset_status FROM assets WHERE asset_id = %s", (asset_id,))
            asset = cursor.fetchone()
            if not asset:
                print(f"Error: No asset found with ID {asset_id}")
                return
            
            if asset[1] != 'Available':
                print(f"Error: Asset '{asset[0]}' is already {asset[1]}!")
                return
            
            # Update asset status
            cursor.execute("UPDATE assets SET asset_status = 'Assigned' WHERE asset_id = %s", (asset_id,))
            
            # Update client's asset field
            cursor.execute("UPDATE clients SET asset = %s WHERE id = %s", (asset[0], client_id))
            
            # Add log entry
            today = date.today()
            cursor.execute("""INSERT INTO logs (client_id, asset_id, action, action_date) 
                             VALUES (%s, %s, 'Assigned', %s)""", (client_id, asset_id, today))
            
            conn.commit()
            print(f"\n✓ Asset '{asset[0]}' assigned to '{client[0]}' successfully!")
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 9: RETURN ASSET
# ========================================
def return_asset():
    """Returns an assigned asset back to inventory"""
    print("\n--- Return Asset ---")
    
    try:
        asset_id = int(input("Enter Asset ID to return: "))
    except ValueError:
        print("Error: Invalid ID!")
        return
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            
            # Check asset status
            cursor.execute("SELECT asset_name, asset_status FROM assets WHERE asset_id = %s", (asset_id,))
            asset = cursor.fetchone()
            
            if not asset:
                print(f"Error: No asset found with ID {asset_id}")
                return
            
            if asset[1] == 'Available':
                print(f"Error: Asset '{asset[0]}' is already Available!")
                return
            
            # Find client with this asset
            cursor.execute("SELECT id FROM clients WHERE asset = %s", (asset[0],))
            client = cursor.fetchone()
            client_id = client[0] if client else None
            
            # Update asset status
            cursor.execute("UPDATE assets SET asset_status = 'Available' WHERE asset_id = %s", (asset_id,))
            
            # Clear asset from client
            if client_id:
                cursor.execute("UPDATE clients SET asset = '' WHERE id = %s", (client_id,))
            
            # Add log entry
            today = date.today()
            cursor.execute("""INSERT INTO logs (client_id, asset_id, action, action_date) 
                             VALUES (%s, %s, 'Returned', %s)""", (client_id, asset_id, today))
            
            conn.commit()
            print(f"\n✓ Asset '{asset[0]}' returned successfully!")
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
            conn.rollback()
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 10: VIEW ALL CLIENTS
# ========================================
def view_all_clients():
    """Displays all clients in database"""
    print("\n--- All Clients ---")
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM clients ORDER BY id")
            clients = cursor.fetchall()
            
            print(f"Total Clients: {len(clients)}\n")
            display_clients(clients)
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 11: VIEW ALL ASSETS
# ========================================
def view_all_assets():
    """Displays all assets in inventory"""
    print("\n--- All Assets ---")
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM assets ORDER BY asset_id")
            assets = cursor.fetchall()
            
            print(f"Total Assets: {len(assets)}\n")
            display_assets(assets)
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            cursor.close()
            conn.close()

# ========================================
# FEATURE 12: VIEW LOGS
# ========================================
def view_logs():
    """Displays all activity logs"""
    print("\n--- Activity Logs ---")
    
    conn = get_connection()
    if conn:
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM logs ORDER BY action_date DESC, log_id DESC")
            logs = cursor.fetchall()
            
            print(f"Total Log Entries: {len(logs)}\n")
            display_logs(logs)
            
        except mysql.connector.Error as err:
            print(f"Error: {err}")
        finally:
            cursor.close()
            conn.close()

# ========================================
# MAIN MENU
# ========================================
def display_menu():
    """Displays main menu options"""
    print("\n" + "="*60)
    print("    ASSET MANAGEMENT SYSTEM - MAIN MENU")
    print("="*60)
    print("1.  Add New Client")
    print("2.  Add New Asset")
    print("3.  Edit Client Details")
    print("4.  Edit Asset Details")
    print("5.  Delete Client")
    print("6.  Delete Asset")
    print("7.  Search Clients")
    print("8.  Search Assets")
    print("9.  Assign Asset to Client")
    print("10. Return Asset")
    print("11. View All Clients")
    print("12. View All Assets")
    print("13. View Activity Logs")
    print("14. Exit Program")
    print("="*60)

def main():
    """Main program execution"""
    print("\n" + "="*60)
    print("  WELCOME TO ASSET MANAGEMENT SYSTEM")
    print("  Class 12 IP Project")
    print("="*60)
    
    # Test database connection
    conn = get_connection()
    if not conn:
        print("\nFailed to connect to database!")
        print("Please check your MySQL credentials in the code.")
        return
    else:
        print("\n✓ Database connected successfully!")
        conn.close()
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-14): ").strip()
        
        if choice == '1':
            add_client()
        elif choice == '2':
            add_asset()
        elif choice == '3':
            edit_client()
        elif choice == '4':
            edit_asset()
        elif choice == '5':
            delete_client()
        elif choice == '6':
            delete_asset()
        elif choice == '7':
            search_clients()
        elif choice == '8':
            search_assets()
        elif choice == '9':
            assign_asset()
        elif choice == '10':
            return_asset()
        elif choice == '11':
            view_all_clients()
        elif choice == '12':
            view_all_assets()
        elif choice == '13':
            view_logs()
        elif choice == '14':
            print("\n" + "="*60)
            print("  Thank you for using Asset Management System!")
            print("  Exiting program...")
            print("="*60 + "\n")
            break
        else:
            print("\n⚠ Invalid choice! Please enter a number between 1-14.")
        
        input("\nPress Enter to continue...")

# ========================================
# PROGRAM ENTRY POINT
# ========================================
if __name__ == "__main__":
    main()