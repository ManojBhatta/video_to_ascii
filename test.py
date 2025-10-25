import os
if os.name == 'nt':
    _ = os.system('cls')  # For Windows
else:
    _ = os.system('clear') # For Linux/macOS