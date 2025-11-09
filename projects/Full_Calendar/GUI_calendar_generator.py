import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import calendar
from datetime import datetime
import json
import os


class EventCalendar:
    def __init__(self):
        self.events = self.load_events()
        self.root = tk.Tk()
        self.root.title("Full Calendar with Event Management")
        self.root.geometry("800x700")
        self.root.config(background="white")
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="white")
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="Full Calendar with Event Management",
            bg="Green",
            fg="white",
            font=("Arial", 18, "bold")
        )
        title_label.pack(pady=10)
        
        # Year selection
        year_frame = tk.Frame(main_frame, bg="white")
        year_frame.pack(pady=10)
        
        tk.Label(year_frame, text="Select Year:", bg="white", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
        self.year_var = tk.StringVar(value=str(datetime.now().year))
        year_options = [str(year) for year in range(2020, 2031)]
        self.year_combo = ttk.Combobox(year_frame, textvariable=self.year_var, values=year_options, state="readonly", width=10)
        self.year_combo.pack(side=tk.LEFT, padx=5)
        self.year_combo.bind("<<ComboboxSelected>>", self.display_calendar)
        
        # Month selection
        month_frame = tk.Frame(main_frame, bg="white")
        month_frame.pack(pady=5)
        
        tk.Label(month_frame, text="Select Month:", bg="white", font=("Arial", 12)).pack(side=tk.LEFT, padx=5)
        self.month_var = tk.StringVar(value=str(datetime.now().month))
        month_options = [str(i) for i in range(1, 13)]
        self.month_combo = ttk.Combobox(month_frame, textvariable=self.month_var, values=month_options, state="readonly", width=10)
        self.month_combo.pack(side=tk.LEFT, padx=5)
        self.month_combo.bind("<<ComboboxSelected>>", self.display_calendar)
        
        # Calendar display area
        self.calendar_frame = tk.Frame(main_frame, bg="white")
        self.calendar_frame.pack(expand=True, fill="both", pady=20)
        
        # Buttons frame
        buttons_frame = tk.Frame(main_frame, bg="white")
        buttons_frame.pack(pady=10)
        
        # Buttons for managing events
        tk.Button(
            buttons_frame, 
            text="Add Event", 
            fg="Black", 
            bg="Light Green", 
            font=("Arial", 10, "bold"),
            command=self.add_event
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            buttons_frame, 
            text="View All Events", 
            fg="Black", 
            bg="Light Green", 
            font=("Arial", 10, "bold"),
            command=self.view_all_events
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            buttons_frame, 
            text="Delete Event", 
            fg="Black", 
            bg="Orange", 
            font=("Arial", 10, "bold"),
            command=self.delete_event
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            buttons_frame, 
            text="Exit", 
            fg="Black", 
            bg="Red", 
            font=("Arial", 10, "bold"),
            command=self.root.quit
        ).pack(side=tk.LEFT, padx=5)
        
        # Display initial calendar
        self.display_calendar()
    
    def load_events(self):
        """Load events from a JSON file"""
        if os.path.exists("calendar_events.json"):
            with open("calendar_events.json", "r") as f:
                return json.load(f)
        return {}
    
    def save_events(self):
        """Save events to a JSON file"""
        with open("calendar_events.json", "w") as f:
            json.dump(self.events, f, indent=2)
    
    def display_calendar(self, event=None):
        """Display calendar for the selected year and month"""
        # Clear previous calendar display
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()
        
        try:
            year = int(self.year_var.get())
            month = int(self.month_var.get())
            
            # Create calendar text
            cal_text = calendar.month(year, month)
            
            # Create text widget to display calendar
            calendar_text = tk.Text(
                self.calendar_frame,
                height=10,
                width=40,
                font=("Consolas", 12),
                state=tk.DISABLED,
                bg="lightgray",
                fg="black"
            )
            calendar_text.pack(pady=10)
            
            # Enable text widget temporarily to insert content
            calendar_text.config(state=tk.NORMAL)
            calendar_text.insert(tk.END, cal_text)
            calendar_text.config(state=tk.DISABLED)
            
            # Also display events for this month
            events_frame = tk.LabelFrame(self.calendar_frame, text="Events for this month", bg="white", font=("Arial", 12, "bold"))
            events_frame.pack(fill="x", pady=10)
            
            # Find events for selected month
            events_listbox = tk.Listbox(events_frame, height=8, font=("Arial", 10))
            events_listbox.pack(fill="both", expand=True, padx=10, pady=5)
            
            month_events = []
            month_key = f"{year}-{month:02d}"
            
            for event_key, event_data in self.events.items():
                event_date = event_data['date']
                if event_date.startswith(month_key):
                    month_events.append(f"{event_key}: {event_data['description']}")
            
            for event in month_events:
                events_listbox.insert(tk.END, event)
                
        except Exception as e:
            messagebox.showerror("Error", f"Error displaying calendar: {str(e)}")
    
    def add_event(self):
        """Add a new event"""
        # Create a new window for adding event
        add_window = tk.Toplevel(self.root)
        add_window.title("Add Event")
        add_window.geometry("400x300")
        add_window.config(bg="white")
        
        # Frame for input fields
        input_frame = tk.Frame(add_window, bg="white")
        input_frame.pack(pady=20)
        
        # Date input
        tk.Label(input_frame, text="Date (YYYY-MM-DD):", bg="white").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        date_entry = tk.Entry(input_frame, width=20)
        date_entry.grid(row=0, column=1, padx=5, pady=5)
        date_entry.insert(0, f"{self.year_var.get()}-{self.month_var.get().zfill(2)}-01")
        
        # Description input
        tk.Label(input_frame, text="Event Description:", bg="white").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        desc_entry = tk.Entry(input_frame, width=20)
        desc_entry.grid(row=1, column=1, padx=5, pady=5)
        
        # Priority input
        tk.Label(input_frame, text="Priority (Low/Medium/High):", bg="white").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        priority_var = tk.StringVar(value="Medium")
        priority_combo = ttk.Combobox(input_frame, textvariable=priority_var, values=["Low", "Medium", "High"], state="readonly", width=17)
        priority_combo.grid(row=2, column=1, padx=5, pady=5)
        
        # Buttons
        button_frame = tk.Frame(add_window, bg="white")
        button_frame.pack(pady=20)
        
        def save_event():
            date = date_entry.get().strip()
            description = desc_entry.get().strip()
            priority = priority_var.get()
            
            if not date or not description:
                messagebox.showerror("Error", "Date and description are required!")
                return
            
            # Validate date format
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError:
                messagebox.showerror("Error", "Invalid date format! Use YYYY-MM-DD")
                return
            
            # Add event to events dictionary
            event_key = f"event_{len(self.events) + 1}"
            self.events[event_key] = {
                "date": date,
                "description": description,
                "priority": priority
            }
            
            # Save events to file
            self.save_events()
            
            # Refresh calendar display
            self.display_calendar()
            
            # Close window
            add_window.destroy()
            messagebox.showinfo("Success", "Event added successfully!")
        
        tk.Button(button_frame, text="Save Event", bg="Light Green", command=save_event).pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Cancel", bg="Orange", command=add_window.destroy).pack(side=tk.LEFT, padx=10)
    
    def view_all_events(self):
        """View all events in a new window"""
        view_window = tk.Toplevel(self.root)
        view_window.title("All Events")
        view_window.geometry("600x400")
        view_window.config(bg="white")
        
        # Frame for event list
        events_frame = tk.Frame(view_window, bg="white")
        events_frame.pack(fill="both", expand=True, pady=10)
        
        # Create a listbox with scrollbar
        scrollbar = tk.Scrollbar(events_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        events_listbox = tk.Listbox(events_frame, font=("Arial", 10), yscrollcommand=scrollbar.set)
        events_listbox.pack(fill="both", expand=True, padx=10, pady=5)
        scrollbar.config(command=events_listbox.yview)
        
        # Insert all events
        if not self.events:
            events_listbox.insert(tk.END, "No events found")
        else:
            for event_key, event_data in self.events.items():
                event_str = f"{event_key}: {event_data['date']} - {event_data['description']} (Priority: {event_data['priority']})"
                events_listbox.insert(tk.END, event_str)
    
    def delete_event(self):
        """Delete an event after showing numbered list of events"""
        if not self.events:
            messagebox.showinfo("Info", "No events to delete!")
            return
        
        # Create a dialog to select event to delete
        delete_window = tk.Toplevel(self.root)
        delete_window.title("Delete Event")
        delete_window.geometry("500x400")
        delete_window.config(bg="white")
        
        # Title
        tk.Label(
            delete_window,
            text="Select an Event to Delete",
            bg="white",
            font=("Arial", 14, "bold")
        ).pack(pady=10)
        
        # Frame for event list
        events_frame = tk.Frame(delete_window, bg="white")
        events_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create listbox with scrollbar
        scrollbar = tk.Scrollbar(events_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        events_listbox = tk.Listbox(events_frame, font=("Arial", 10), yscrollcommand=scrollbar.set)
        events_listbox.pack(fill="both", expand=True)
        scrollbar.config(command=events_listbox.yview)
        
        # Add events to listbox with numbering
        event_keys = list(self.events.keys())
        for i, event_key in enumerate(event_keys):
            event_data = self.events[event_key]
            event_str = f"{i+1}. {event_data['date']} - {event_data['description']} (Priority: {event_data['priority']})"
            events_listbox.insert(tk.END, event_str)
        
        # Frame for buttons
        button_frame = tk.Frame(delete_window, bg="white")
        button_frame.pack(pady=10)
        
        def confirm_delete():
            selection = events_listbox.curselection()
            if not selection:
                messagebox.showwarning("Warning", "Please select an event to delete!")
                return
            
            # Get the selected event index
            selected_index = selection[0]
            event_key = event_keys[selected_index]
            
            # Confirm deletion
            if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete the following event?\n\n{events_listbox.get(selected_index)}"):
                # Delete the event
                del self.events[event_key]
                self.save_events()
                
                # Refresh calendar display
                self.display_calendar()
                
                # Refresh the list to reflect the deletion
                events_listbox.delete(selected_index)
                
                # Update event keys list
                updated_event_keys = list(self.events.keys())
                
                # Rebuild the list with updated numbering
                events_listbox.delete(0, tk.END)
                for i, event_key in enumerate(updated_event_keys):
                    event_data = self.events[event_key]
                    event_str = f"{i+1}. {event_data['date']} - {event_data['description']} (Priority: {event_data['priority']})"
                    events_listbox.insert(tk.END, event_str)
                
                messagebox.showinfo("Success", "Event deleted successfully!")
        
        tk.Button(button_frame, text="Delete Selected Event", bg="Orange", command=confirm_delete).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancel", bg="Light Gray", command=delete_window.destroy).pack(side=tk.LEFT, padx=5)
    
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = EventCalendar()
    app.run()
