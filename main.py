# ==================================================================
# MAIN APPLICATION LOGIC / GUI HANDLER
# File: /home/a/suyubdc/main.py
# Purpose: Main entry point for the application. Manages GUI state and directs flow.
# Framework Recommendation: Kivy (conceptual for cross-platform GUI).
# ==================================================================

from database import initialize_database, get_connection
from api_manager import APIManager # <-- NEW: Import the dedicated API handler
import logging
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class VocabTrainerApp:
    """
    High-level class simulating the main application window and state machine.
    Handles state transitions between the 13 menu items.
    """
    def __init__(self):
        global db_conn
        logging.info("--- Initializing Vocab Trainer Application ---")
        
        # Phase 1: Database Setup
        initialize_database()
        self.db_conn = get_connection() 
        
        # Phase 2: API Handler initialization
        self.api_handler = APIManager(self.db_conn)

        logging.info("Application initialization success. Attempting to sync starting URLs...")
        # Attempt to load and sync global configuration URLs upon startup
        self.sync_global_urls()

    def sync_global_urls(self):
        """
        Calls the API Manager to fetch and store the required base URLs (1.4 & 1.5).
        """
        logging.info("Syncing Base URLs (1.4 & 1.5)...")
        # This delegates the dirty work to the specialized API manager
        self.api_handler.set_res_base_url()
        self.api_handler.set_word_list_base_url()
        

    def display_startup_dashboard(self):
        """
        1.2 Dashboard Display Logic. Calculates and displays user status.
        """
        logging.info("--- Running Dashboard Logic (1.2) ---")
        # Placeholder: Query DB for stats, calculate percentage, and print status.
        print("Dashboard Display: [Calculated Status Display Area]")


    def navigate_to_menu(self, menu_id: str):
        """
        Routes the user based on the menu selection (e.g., 'settings', 'memorization').
        This function manages the primary application state machine.
        """
        logging.warning(f"Transitioning to Menu: {menu_id} (Logic to be implemented in Phase 3/4)")
        pass


if __name__ == '__main__':
    # --- Pseudo-Application Startup ---
    print("==================================================================")
    print("VOCAB TRAINER APPLICATION STARTING (Phase 1 & 2 - Infrastructure Setup)")
    print("==========================================================================")
    
    try:
        with VocabTrainerApp() as App:
            App.display_startup_dashboard()
            
            print("\nADVANCED MENU STRUCTURE MAPPED (Ready for Configuration):")
            print("1.1.1 配置 (Settings): Handled by API Manager.")
            print("1.1.4 单词记忆 (Memorization): Core Logic Phase.")
            print("1.1.9 生词 (New Vocab): Core Logic Phase.")
            print("\n[Ready to proceed to Phase 2: Confirmation & Schema Integration]")
            
    except Exception as e:
        logging.critical(f"FATAL STARTUP ERROR: {e}")
    finally:
        pass
