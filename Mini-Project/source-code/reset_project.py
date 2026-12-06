# ==========================================
# DEIVS - DATABASE RESET MODULE
# ==========================================

import sqlite3

from app_paths import get_database_path


def reset_database():
    """Clear evidence records from the same database used by the application."""

    print("\n========================================")
    print("          DEIVS RESET SYSTEM")
    print("========================================")

    print("\nWARNING: THIS ACTION IS PERMANENT!")
    print("\nThe following data will be deleted:")
    print("1. All registered evidence records")
    print("2. All verification history")
    print("3. All existing Evidence IDs")

    print("\nThe following will be preserved:")
    print("1. Original evidence files")
    print("2. Generated PDF reports")
    print("3. Database structure")
    print("4. Python project files")

    confirmation = input("\nType RESET to confirm: ").strip()
    if confirmation != "RESET":
        print("\nDatabase reset cancelled!")
        return False

    connection = None
    try:
        connection = sqlite3.connect(str(get_database_path()))
        connection.execute("PRAGMA foreign_keys = ON")
        cursor = connection.cursor()

        # Delete dependent rows before their parent evidence records.
        cursor.execute("DELETE FROM verification_history")
        cursor.execute("DELETE FROM evidence")
        cursor.execute(
            "DELETE FROM sqlite_sequence "
            "WHERE name IN ('evidence', 'verification_history')"
        )
        connection.commit()

        print("\n========================================")
        print("       DATABASE RESET SUCCESSFUL!")
        print("========================================")
        print("\nAll evidence records deleted.")
        print("Verification history cleared.")
        print("Evidence IDs reset to 1.")
        print("Database structure preserved.")
        print("\nDEIVS IS READY FOR A FRESH START!")
        return True

    except sqlite3.Error as error:
        if connection:
            connection.rollback()
        print("\nDatabase reset failed!")
        print("Error:", error)
        return False

    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    reset_database()
