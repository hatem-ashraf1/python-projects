import os

# --- HELPER: Resets file to initial state before each question ---
def reset_environment():
    """Resets sample.txt to the default state and cleans up created files."""
    # Default content
    content = "Hello\nWorld\nPython"
    with open("sample.txt", "w") as f:
        f.write(content)
    
    # Remove files created in specific questions if they exist
    if os.path.exists("new_file.txt"):
        os.remove("new_file.txt")
    if os.path.exists("non_existent_file.txt"):
        os.remove("non_existent_file.txt")

# ==========================================
# EASY QUESTIONS (1-10)
# ==========================================

def q01_read_all():
    print("--- Q1: Reading a file ---")
    reset_environment()
    
    f = open("sample.txt", "r")
    print(f.read())
    f.close()

def q02_read_line():
    print("--- Q2: Reading first line ---")
    reset_environment()
    
    f = open("sample.txt", "r")
    print(f.readline())
    f.close()

def q03_default_mode():
    print("--- Q3: Default mode ---")
    reset_environment()
    
    f = open("sample.txt")
    print(f"Mode used: {f.mode}")
    f.close()

def q04_append_mode():
    print("--- Q4: Appending content ---")
    reset_environment()
    
    f = open("sample.txt", "a")
    f.write("Code")
    f.close()

    f = open("sample.txt", "r")
    print(f.read())
    f.close()

def q05_write_overwrite():
    print("--- Q5: Write Mode (Overwrite) ---")
    reset_environment()
    
    f = open("sample.txt", "w")
    f.write("New")
    f.close()

    f = open("sample.txt", "r")
    print(f.read())
    f.close()

def q06_read_chars():
    print("--- Q6: Reading specific characters ---")
    reset_environment()
    
    f = open("sample.txt", "r")
    print(f.read(4))
    f.close()

def q07_file_not_found():
    print("--- Q7: File Not Found Error ---")
    reset_environment()
    # Ensure the file definitely doesn't exist
    if os.path.exists("non_existent_file.txt"):
        os.remove("non_existent_file.txt")

    try:
        f = open("non_existent_file.txt", "r")
    except FileNotFoundError:
        print("Error detected: FileNotFoundError")

def q08_exclusive_creation_success():
    print("--- Q8: Exclusive Creation (Success) ---")
    reset_environment() # Ensures new_file.txt is deleted first
    
    f = open("new_file.txt", "x") # in x mode, you can "create and write" only 
    f.write("Success")
    f.close()

    f = open("new_file.txt")
    print(f.read())
    f.close()

def q09_check_closed():
    print("--- Q9: Check Closed Status ---")
    reset_environment()
    
    f = open("sample.txt", "r")
    f.close()
    print(f"Is closed? {f.closed}") #true

def q10_context_manager():
    print("--- Q10: Context Manager ---")
    reset_environment()
    
    with open("sample.txt", "r") as f:
        pass
    print(f"Is closed? {f.closed}")

# ==========================================
# MEDIUM QUESTIONS (11-17)
# ==========================================

def q11_exclusive_creation_fail():
    print("--- Q11: Exclusive Creation (Failure) ---")
    reset_environment() # sample.txt exists
    
    try:
        fileName = "sample.txt"
        f = open(fileName, "x")
    except FileExistsError:
        print(f"Failed: FileExistsError ({fileName} already exists)")

def q12_wrong_op_read():
    print("--- Q12: Writing in 'r' mode ---")
    reset_environment()
    
    try:
        f = open("sample.txt", "r")
        f.write("Test")
    except Exception as e:
        print(f"Error: {type(e).__name__}")

def q13_wrong_op_write():
    print("--- Q13: Reading in 'w' mode ---")
    reset_environment()
    
    try:
        f = open("sample.txt", "w")
        print(f.read())
    except Exception as e:
        print(f"Error: {type(e).__name__}")

def q14_tell_position():
    print("--- Q14: Tell Position ---")
    reset_environment()
    
    f = open("sample.txt", "r")
    f.read(5) # Reads "Hello"
    print(f"Cursor Position: {f.tell()}")
    f.close()

def q15_readlines_len():
    print("--- Q15: Readlines Length ---")
    reset_environment()
    
    f = open("sample.txt", "r")
    lst = f.readlines()
    print(f"Number of lines: {len(lst)}")
    f.close()

def q16_seek_basic():
    print("--- Q16: Seek Basic ---")
    reset_environment()
    
    f = open("sample.txt", "r")
    f.read(5)
    f.seek(0) # Go back to start
    print(f"Read after seek: {f.read(5)}")
    f.close()

def q17_double_read():
    print("--- Q17: Double Read ---")
    reset_environment()
    
    f = open("sample.txt", "r")
    data1 = f.read()
    f.seek(2)
    data2 = f.read()
    print(f"Length of second read: {data1}")
    print(f"Length of second read: {data2}")
    f.close()

# ==========================================
# HARD QUESTIONS (18-20)
# ==========================================

def q18_truncation_trap():
    print("--- Q18: The 'w' mode truncation trap ---")
    reset_environment()
    
    try:
        with open("sample.txt", "w") as f:
            # Error occurs BEFORE we write anything, 
            # but file was already opened in 'w'
            x = 1 / 0 
            f.write("New Data")
    except ZeroDivisionError:
        pass

    with open("sample.txt", "r") as f:
        content = f.read()
        print(f"File content length: {len(content)}") 
        # (Should be 0 because 'w' wiped it immediately)

def q19_seek_in_append():
    print("--- Q19: Seek in Append Mode ---")
    reset_environment()
    
    f = open("sample.txt", "a")
    f.seek(0) # Try to go to start
    f.write("Z") # 'a' forces this to the end anyway
    f.close()

    f = open("sample.txt", "r")
    print(f.read())
    f.close()

def q20_newline_bytes():
    print("--- Q20: Text Mode Newline Bytes ---")
    print("(Note: Output depends on OS. Windows = 3, Unix/Mac = 2)")
    
    # Manually creating a specific file for this test
    f = open("sample.txt", "w") 
    f.write("A\nB")
    f.close()

    f = open("sample.txt", "r")
    first = f.read(1) # "A"
    newline = f.read(1) # "\n"
    print(f"Bytes processed (tell): {f.tell()}")
    f.close()


# ==========================================
# MAIN EXECUTION BLOCK
# Uncomment the question you want to run
# ==========================================

if __name__ == "__main__":
    # --- EASY ---
    # q01_read_all()
    # q02_read_line()
    # q03_default_mode()
    # q04_append_mode()
    # q05_write_overwrite()
    # q06_read_chars()
    # q07_file_not_found()
    # q08_exclusive_creation_success()  
    # q09_check_closed()
    # q10_context_manager()
    ###############################--------------------------#######################

    # --- MEDIUM ---
    # q11_exclusive_creation_fail()
    # q12_wrong_op_read()
    # q13_wrong_op_write()
    # q14_tell_position()
    # q15_readlines_len()
    # q16_seek_basic()
    # q17_double_read()
    ##############################---------------------------########################

    # --- HARD ---
    # q18_truncation_trap()
    # q19_seek_in_append()
    # q20_newline_bytes()
    ##############################---------------------------########################
    
    pass




# 'x' create & write
# 'x+' create & write & read


# content = "hello\nhatem\nahmed"

# with open("ll.txt", 'x+') as f:
#     f.write(content)
#     f.seek(0)
#     print(f.read())