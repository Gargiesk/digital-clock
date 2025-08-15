# Import necessary libraries
import tkinter as tk
from time import strftime

# Create the main application window
root = tk.Tk()
root.title("Digital Clock")  # Set the title of the window
root.geometry("400x150")     # Set the window size (width x height)
root.resizable(False, False) # Make the window non-resizable
root.configure(bg='black')   # Set background color to black

# Function to update the time display
def update_time():
    # Get the current time using strftime with format HH:MM:SS
    current_time = strftime("%H:%M:%S %p")  # %p gives AM/PM
    
    # Update the label text with current time
    time_label.config(text=current_time)
    
    # Schedule the function to run again after 1000ms (1 second)
    time_label.after(1000, update_time)

# Function to update the date display
def update_date():
    # Get the current date using strftime with format Day, Month DD, YYYY
    current_date = strftime("%A, %B %d, %Y")  # e.g., "Monday, January 01, 2023"
    
    # Update the date label text
    date_label.config(text=current_date)
    
    # Schedule the function to run again after 60000ms (1 minute)
    # This is sufficient since date doesn't change every second
    date_label.after(60000, update_date)

# Create a label for displaying time
time_label = tk.Label(
    root, 
    font=('Helvetica', 48, 'bold'),  # Set font family, size and style
    bg='black',                      # Background color same as window
    fg='cyan'                        # Foreground (text) color
)
time_label.pack(pady=20)  # Add padding on top and bottom

# Create a label for displaying date
date_label = tk.Label(
    root,
    font=('Helvetica', 14),  # Smaller font for date
    bg='black',              # Background color
    fg='white'               # Text color
)
date_label.pack()

# Call the functions to start updating time and date
update_time()
update_date()

# Start the Tkinter event loop
root.mainloop()