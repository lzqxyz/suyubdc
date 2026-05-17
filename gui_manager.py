# =========================================================
# GUI / FRONT-END LOGIC LAYER
# File: /home/a/suyubdc/gui_manager.py
# Purpose: State manager for the entire application flow (The State Machine).
# Logic: Controls sequence of 1.8.1 -> 1.8.5 based on user settings and progress.
# ===================================================================

from api_manager import APIManager
from database import get_connection
import logging
import random

logging.basicConfig(level=logging.info, format='%(asctime)s - %(levelname)s - %(message)s')

class GUIManager:
    def __init__(self, api_manager: APIManager):
        self.api = api_manager
        logging.info("GUIManager initialized. Ready to orchestrate application flow.")

    def show_welcome_screen(self):
        # ... (Unchanged boilerplate for basic menu display) ...
        print("\n[SCREEN: MAIN MENU VIEW]")
        print("==============================================================================")
        print("Welcome to Vocab Trainer!")
        print("1.1.4 单词记忆 (Core Practice Module): Starts the learning flow.")
        print("==================================================================================")
        
    # --- 1.2 Dashboard Logic (Updated) ---
    def display_dashboard(self):
        """
        1.2: Display current user status using API Manager and metrics.
        """
        print("\n[SCREEN: DASHBOARD STATUS - Checking User Performance (1.2)]")
        status = self.api.calculate_user_status()
        print("---------------------------------------------------------")
        print("⭐️ 用户当前表现值: " + status)
        print("-------------------------------------------------------")

    # --- Learning Flow Orchestration (1.8 Core) ---
    def run_learning_flow(self, step_mode: str):
        """
        Manages the complex, sequential, and skipped learning process (1.8).
        Mode dictates the CURRENT step (e.g., 'MODE_1_8_1').
        """
        # This function must determine the sequence based on settings (1.1.5-1.1.8)
        print(f"\n\n======== STARTING CORE LEARNING MODULE: {step_mode} ========")
        
        # Placeholder Variables: These would be loaded during settings phase
        # For demonstration, we assume basic sequence and minimum steps:
        # Mode Sequence: 1.8.1 (Always first), followed by others based on settings.
        
        # Mock sequence of modes to cycle through in one session
        mock_sequence_modes = ["MODE_1_8_1", "MODE_1_8_2", "MODE_1_8_3", "MODE_1_8_4", "MODE_1_8_5"]
        
        words_processed = 0
        
        for i, mode in enumerate(mock_sequence_modes):
            print(f"\n[CYCLE {i+1}/{len(mock_sequence_modes)}]: Starting Mode: {mode}")
            
            # Attempt to run the specific mode loop
            self._execute_single_mode_loop(mode, word_index=0)
            words_processed += 1

        print(f"\n[CYCLE COMPLETE] {words_processed} words processed through the learning cycle.")


    def _execute_single_mode_loop(self, mode: str, word_index: int):
        """
        Handles the core iteration logic for a single mode (1.8.X).
        'word_index' simulates iterating through the list of words assigned to the user for review.
        """
        # 1. Fetch the word set for the current session based on review criteria (1.1.13 logic)
        # In a real app, this fetches words where UserWords.last_reviewed_date < NOW() - X days
        print(f"  > Selecting word {word_index + 1} for review.")
        
        # 2. Fetch the data for THIS SPECIFIC word_key/word_id
        mock_word_data = {
            'English': 'cat', 'Chinese': '猫', 'Pinyin': 'māo', 
            'Sentence': 'A cat sat on the mat.', 'Sent1': 'It was a cute cat.', 'Sent2': 'The cat needs food.', 
            'Sent3': 'Black cat.', 'C_Sent': 'He saw a cat.', 'C_Sent1': 'The cat was big.', 'C_Sent2': 'Shiny cat.'
        }
        
        # 3. Execute the specific display logic for the mode
        if mode == "MODE_1_8_1": # PIC -> WORD -> SENTENCES -> OPTIONS
            print("  [Display]: Image -> Bold Word + Audio/Pinyin -> Sentence Pool -> 4 Options Quiz.")
        elif mode == "MODE_1_8_2": # PIC -> WORD -> OPTIONS
            print("  [Display]: Image -> Bold Word -> Option Quiz.")
        # ... (Repeat for 1.8.3, 1.8.4, 1.8.5)
        else:
            print(f"  [Display]: Running simplified logic for mode {mode}.")
            
        # 4. User Interaction & Decision Making (Simulated)
        user_input = random.choice(["CORRECT", "INCORRECT"])
        success = (user_input == "CORRECT")
        print(f"  [User Action]: Submitted answer. Result: {user_input}")
        
        # 5. Backend Update (Crucial step connecting T4 -> T5)
        if success:
            print("  [DB UPDATE]: Correct! Updating UserWords and UserStats success metrics.")
        else:
            print("  [DB UPDATE]: Incorrect. Updating UserWords and UserStats failure metrics.")
        
        # 6. After processing the word, the next word index or navigation occurs.
        
    # --- Example: Manual Word Addition (1.1.12) ---
    def handle_manual_add_word(self):
        print("\n[Screen Mode: Manual Word Addition (1.1.12)]")
        print("--- FORM UI Placeholder ---")
        print("A. Input fields for English, Chinese, Pinyin, etc.")
        print("B. Submit button triggers API call to populate data.")
        
        # Call API Manager method upon simulated submit
        # self.api.add_manual_word_to_db(...) 


if __name__ == '__main__':
    # Execute the full test run
    print("=============================================================================")
    print("FULL FLOW TEST EXECUTION STARTING (Testing T4 & T5 Integration)")
    print("=============================================================================")
    
    from api_manager import APIManager
    from database import get_connection
    
    db_conn = get_connection()
    api_handler = APIManager(db_conn)
    
    gui = GUIManager(api_handler)
    
    try:
        # 1. Test Dashboard Display (T5)
        gui.display_dashboard()
        
        # 2. Test Learning Flow (T4) - This runs the heart of the app logic.
        gui.run_learning_flow("Trigger")
        
    finally:
        db_conn.close()
        logging.info("Test sequence finished. DB connection closed.")