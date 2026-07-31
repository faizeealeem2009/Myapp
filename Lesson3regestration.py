from tkinter import *
from tkinter import messagebox
import csv
import re
import random
import sys
from pathlib import Path

if getattr(sys, "frozen", False):
    DATA_FILE = Path(sys.executable).with_name("register.csv")
else:
    DATA_FILE = Path(__file__).with_name("register.csv")
suggestion_popup = None


def ensure_data_file():
    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="") as user_file:
            csv.writer(user_file).writerow(
                ["First Name", "Last Name", "Gender", "Address", "City", "Hobbies", "Password"]
            )
'''
with open("register.csv","w",newline="") as f1:
    csvWriter=csv.writer(f1)
    csvWriter.writerow(["First Name","Last Name","Gender","Address","City","Hobbies","Password"])

'''
def submit_data():
    ensure_data_file()
    first_name = fname.get().strip()
    last_name = lname.get().strip()
    user_address = address.get().strip()
    city_name = city.get().strip()
    password = passvalue1.get()
    repeated_password = passvalue2.get()

    if not all((first_name, last_name, user_address, city_name,
                password, repeated_password)):
        messagebox.showerror("Missing input", "Please enter all required values.")
    elif not re.fullmatch(r"[A-Za-z][A-Za-z '-]*", first_name):
        messagebox.showerror("Invalid first name", "Use letters, spaces, apostrophes, or hyphens only.")
    elif not re.fullmatch(r"[A-Za-z][A-Za-z '-]*", last_name):
        messagebox.showerror("Invalid last name", "Use letters, spaces, apostrophes, or hyphens only.")
    elif len(user_address) < 5:
        messagebox.showerror("Invalid address", "The address must contain at least 5 characters.")
    elif not re.fullmatch(r"[A-Za-z][A-Za-z '-]*", city_name):
        messagebox.showerror("Invalid city", "Use letters, spaces, apostrophes, or hyphens only.")
    elif gender.get() not in {"Male", "Female"}:
        messagebox.showerror("Missing gender", "Please select a gender.")
    elif not any((cricket.get(), football.get(), chess.get())):
        messagebox.showerror("Missing hobby", "Please select at least one hobby.")
    elif len(password) < 8 or not re.search(r"[A-Z]", password) or not re.search(r"[a-z]", password) or not re.search(r"\d", password):
        messagebox.showerror("Weak password", "Use at least 8 characters with uppercase, lowercase, and a number.")
    elif password != repeated_password:
        messagebox.showwarning("Password warning", "Passwords do not match.")
    else:
        firstname = first_name
        lastname = last_name
        add = user_address
        ct = city_name
        gd=gender.get()
        hobbies=""
        if cricket.get():
            hobbies += "Cricket "

        if football.get():
            hobbies += "Football "

        if chess.get():
            hobbies += "Chess "

        passwd = password

        regdata = [firstname, lastname, gd, add, ct, hobbies, passwd]

        with DATA_FILE.open("a", newline="") as f1:
            csvWriter=csv.writer(f1)
            csvWriter.writerow(regdata)
            E1.delete(0,END)
            E2.delete(0,END)
            E3.delete(0,END)
            E4.delete(0,END)
            E5.delete(0,END)
            E6.delete(0,END)
            show_congratulations(firstname)

def showhidepass1():
    if mypass1.get():
        E5.config(show="")
    else:
        E5.config(show="*")

def showhidepass2():
    if mypass2.get():
        E6.config(show="")
    else:
        E6.config(show="*")


def get_saved_values(column_index):
    values = []
    try:
        with DATA_FILE.open(newline="") as user_file:
            users = csv.reader(user_file)
            next(users, None)
            for user in users:
                if len(user) > column_index:
                    value = user[column_index].strip()
                    if value and value.casefold() not in {item.casefold() for item in values}:
                        values.append(value)
    except FileNotFoundError:
        pass
    return values


def close_suggestions():
    global suggestion_popup

    if suggestion_popup is not None and suggestion_popup.winfo_exists():
        suggestion_popup.destroy()
    suggestion_popup = None


def choose_suggestion(event, entry, listbox):
    selection = listbox.curselection()
    if selection:
        entry.delete(0, END)
        entry.insert(0, listbox.get(selection[0]))
    close_suggestions()
    entry.focus_set()


def show_suggestions(event, entry, column_index):
    global suggestion_popup

    query = entry.get().strip().casefold()
    values = [
        value for value in get_saved_values(column_index)
        if not query or value.casefold().startswith(query)
    ][:6]

    close_suggestions()
    if not values:
        return

    suggestion_popup = Toplevel(root)
    suggestion_popup.overrideredirect(True)
    suggestion_popup.attributes("-topmost", True)
    suggestion_popup.geometry(
        f"{entry.winfo_width()}x{min(len(values), 6) * 26}"
        f"+{entry.winfo_rootx()}+{entry.winfo_rooty() + entry.winfo_height()}"
    )

    listbox = Listbox(
        suggestion_popup,
        font=("Calibri", 12),
        height=min(len(values), 6),
        activestyle="none",
        selectbackground="#1769aa",
        selectforeground="white",
    )
    listbox.pack(fill="both", expand=True)
    for value in values:
        listbox.insert(END, value)
    listbox.bind("<ButtonRelease-1>", lambda click: choose_suggestion(click, entry, listbox))
    listbox.bind("<Return>", lambda press: choose_suggestion(press, entry, listbox))
    listbox.selection_set(0)

def animate_checkmark(animation_window, canvas, message_label, username,
                      close_window, particles, step=0):
    if step <= 18:
        check_step = min(step, 10)
        canvas.coords("check_first", 220, 130, 220 + check_step * 4, 130 + check_step * 4)
        second_step = max(0, step - 10)
        canvas.coords("check_second", 260, 170, 260 + second_step * 7, 170 - second_step * 7)
        canvas.itemconfig("success_ring", width=2 + step // 5)
        message_label.config(text="", font=("Calibri", 22, "bold"))
        for particle in particles:
            canvas.move(particle[0], particle[1], particle[2])
        animation_window.after(
            45, animate_checkmark, animation_window, canvas, message_label,
            username, close_window, particles, step + 1,
        )
    elif step <= 42:
        message_label.config(text="Congratulations!", font=("Calibri", 22, "bold"))
        canvas.itemconfig("subtitle", text=f"Welcome, {username}")
        for particle in particles:
            canvas.move(particle[0], particle[1], particle[2])
        animation_window.after(
            60, animate_checkmark, animation_window, canvas, message_label,
            username, close_window, particles, step + 1,
        )
    else:
        for particle in particles:
            canvas.move(particle[0], particle[1], particle[2])
        animation_window.after(1100, finish_success, animation_window, close_window)


def finish_success(animation_window, close_window=None):
    if close_window is not None:
        close_window.deiconify()
    animation_window.grab_set()


def close_success_window(animation_window, close_window=None):
    animation_window.grab_release()
    animation_window.destroy()
    if close_window is not None:
        close_window.deiconify()


def show_congratulations(username, close_window=None):
    global animation_window

    if close_window is not None:
        close_window.withdraw()
    animation_window = Toplevel(root)
    animation_window.title("Congratulations")
    animation_window.resizable(False, False)
    animation_window.geometry("520x350")
    animation_window.configure(bg="#eaf1f5")
    animation_window.transient(root)
    animation_window.grab_set()

    root.update_idletasks()
    x_position = root.winfo_x() + (root.winfo_width() - 520) // 2
    y_position = root.winfo_y() + (root.winfo_height() - 350) // 2
    animation_window.geometry(f"520x350+{x_position}+{y_position}")

    canvas = Canvas(animation_window, width=520, height=350, bg="#eaf1f5", highlightthickness=0)
    canvas.pack()
    canvas.create_rectangle(28, 24, 492, 326, fill="white", outline="")
    canvas.create_rectangle(28, 24, 492, 34, fill="#21a366", outline="")
    canvas.create_oval(174, 58, 346, 230, fill="#d8f5e5", outline="", tags="success_ring")
    canvas.create_oval(190, 74, 330, 214, fill="#21a366", outline="")
    canvas.create_line(220, 130, 220, 130, fill="white", width=11, capstyle=ROUND, tags="check_first")
    canvas.create_line(260, 170, 260, 170, fill="white", width=11, capstyle=ROUND, tags="check_second")
    message_label = Label(
        animation_window, text="", bg="white", fg="#12324a",
        font=("Calibri", 22, "bold"),
    )
    canvas.create_window(260, 265, window=message_label)
    canvas.create_text(260, 296, text="", fill="#6b7c87", font=("Calibri", 13), tags="subtitle")
    close_button = Button(
        animation_window,
        text="Close",
        command=lambda: close_success_window(animation_window, close_window),
        font=("Calibri", 11, "bold"),
        bg="#12324a",
        fg="white",
        activebackground="#1d536f",
        activeforeground="white",
        relief=FLAT,
        padx=18,
        pady=4,
        cursor="hand2",
    )
    canvas.create_window(260, 317, window=close_button)
    animation_window.protocol(
        "WM_DELETE_WINDOW",
        lambda: close_success_window(animation_window, close_window),
    )

    particle_colors = ("#21a366", "#f4b400", "#e85d75", "#1769aa")
    particles = []
    for _ in range(18):
        x_position = random.randint(55, 465)
        y_position = random.randint(-20, 30)
        particle = canvas.create_rectangle(
            x_position, y_position, x_position + 6, y_position + 10,
            fill=random.choice(particle_colors), outline="",
        )
        particles.append((particle, random.choice((-2, -1, 1, 2)), random.randint(3, 6)))

    animate_checkmark(animation_window, canvas, message_label, username, close_window, particles)


def login_user():
    ensure_data_file()
    username = login_name.get().strip()
    password = login_password.get()

    if not username or not password:
        messagebox.showerror("Missing input", "Enter your first name and password.", parent=login_window)
        return

    try:
        with DATA_FILE.open(newline="") as user_file:
            users = csv.reader(user_file)
            next(users, None)
            authenticated = any(
                len(user) >= 7 and user[0].strip().casefold() == username.casefold()
                and user[6] == password
                for user in users
            )
    except FileNotFoundError:
        messagebox.showerror("Login error", "No registered users were found.", parent=login_window)
        return

    if authenticated:
        show_congratulations(username, login_window)
    else:
        messagebox.showerror("Login failed", "First name or password is incorrect.", parent=login_window)


def open_login_window():
    global login_window, login_name, login_password

    login_window = Toplevel(root)
    login_window.title("Student Login")
    login_window.resizable(False, False)

    Label(login_window, text="First name:", font=("Calibri", 14)).grid(
        row=0, column=0, padx=10, pady=10
    )
    login_name = StringVar()
    Entry(login_window, textvariable=login_name, font=("Calibri", 14)).grid(
        row=0, column=1, padx=10, pady=10
    )

    Label(login_window, text="Password:", font=("Calibri", 14)).grid(
        row=1, column=0, padx=10, pady=10
    )
    login_password = StringVar()
    Entry(login_window, textvariable=login_password, show="*", font=("Calibri", 14)).grid(
        row=1, column=1, padx=10, pady=10
    )

    Button(login_window, text="Login", command=login_user, font=("Calibri", 14, "bold")).grid(
        row=2, column=0, columnspan=2, padx=10, pady=10
    )
root=Tk()
root.title("Student Registration Form")
#root.geometry("600x400")
root.resizable(False,False)

gender=StringVar()
mypass1=BooleanVar()
mypass2=BooleanVar()
fname=StringVar()
lname=StringVar()
address=StringVar()
city=StringVar()
cricket=BooleanVar()
football=BooleanVar()
chess=BooleanVar()
passvalue1=StringVar()
passvalue2=StringVar()

L1=Label(root,text="Student Registration Form",font=("Calibri",20,"bold"))
L1.grid(row=0,column=0,columnspan=2,padx=10,pady=10)

L2=Label(root,text="Enter First Name:",font=("Calibri",14,"normal"))
L2.grid(row=1,column=0,padx=10,pady=10)

L3=Label(root,text="Enter Last Name:",font=("Calibri",14,"normal"))
L3.grid(row=1,column=1,padx=10,pady=10)

E1=Entry(root,font=("Calibri",14,"normal"),textvariable=fname)
E1.grid(row=2,column=0,padx=10,pady=10)
E1.bind("<KeyRelease>", lambda event: show_suggestions(event, E1, 0))
E1.bind("<FocusOut>", lambda event: root.after(150, close_suggestions))

E2=Entry(root,font=("Calibri",14,"normal"),textvariable=lname)
E2.grid(row=2,column=1,padx=10,pady=10)
E2.bind("<KeyRelease>", lambda event: show_suggestions(event, E2, 1))
E2.bind("<FocusOut>", lambda event: root.after(150, close_suggestions))

L4=Label(root,text="Enter Address: ",font=("Calibri",14,"normal"))
L4.grid(row=3,column=0,padx=10,pady=10)

L5=Label(root,text="Enter City Name:",font=("Calibri",14,"normal"))
L5.grid(row=3,column=1,padx=10,pady=10)

E3=Entry(root,font=("Calibri",14,"normal"),textvariable=address)
E3.grid(row=4,column=0,padx=10,pady=10)
E3.bind("<KeyRelease>", lambda event: show_suggestions(event, E3, 3))
E3.bind("<FocusOut>", lambda event: root.after(150, close_suggestions))

E4=Entry(root,font=("Calibri",14,"normal"),textvariable=city)
E4.grid(row=4,column=1,padx=10,pady=10)
E4.bind("<KeyRelease>", lambda event: show_suggestions(event, E4, 4))
E4.bind("<FocusOut>", lambda event: root.after(150, close_suggestions))

L6=Label(root,text="Select Gender: ",font=("Calibri",16,"bold"))
L6.grid(row=5,column=0,columnspan=2,padx=10,pady=10)

L7=Label(root,text="Male ",font=("Calibri",14,"normal"))
L7.grid(row=6,column=0)

L8=Label(root,text="Female",font=("Calibri",14,"normal"))
L8.grid(row=6,column=1)

R1=Radiobutton(root,value="Male",variable=gender)
R1.grid(row=7,column=0)

R2=Radiobutton(root,value="Female",variable=gender)
R2.grid(row=7,column=1)

L9=Label(root,text="Select Hobbies:",font=("Calibri",16,"bold"))
L9.grid(row=8,column=0,columnspan=2)

C1=Checkbutton(root,text="Cricket",font=("Calibri",14,"bold"),variable=cricket)
C1.grid(row=9,column=0)

C2=Checkbutton(root,text="Football",font=("Calibri",14,"bold"),variable=football)
C2.grid(row=10,column=0)

C3=Checkbutton(root,text="Chess",font=("Calibri",14,"bold"),variable=chess)
C3.grid(row=11,column=0)

L10=Label(root,text="Type password: ",font=("Calibri",16,"bold"))
L10.grid(row=12,column=0,columnspan=2)

E5=Entry(root,font=("Calibri",14,"normal"),show="*",textvariable=passvalue1)
E5.grid(row=13,column=0,padx=10,pady=10)

C4=Checkbutton(root,text="Show/Hide Password",variable=mypass1,font=("Calibri",14,"bold"),command=showhidepass1)
C4.grid(row=13,column=1)

L11=Label(root,text="Verify password: ",font=("Calibri",16,"bold"))
L11.grid(row=14,column=0,columnspan=2)

E6=Entry(root,font=("Calibri",14,"normal"),show="*",textvariable=passvalue2)
E6.grid(row=15,column=0,padx=10,pady=10)

C5=Checkbutton(root,text="Show/Hide Password",variable=mypass2,font=("Calibri",14,"bold"),command=showhidepass2)
C5.grid(row=15,column=1)

B1=Button(root,text="Submit",command=submit_data,font=("Calibri",14,"bold"),bg="green",padx=50,pady=5)
B1.grid(row=16,column=0,padx=10,pady=10,columnspan=2)

B2=Button(root,text="Login",command=open_login_window,font=("Calibri",14,"bold"),padx=50,pady=5)
B2.grid(row=17,column=0,padx=10,pady=10,columnspan=2)

root.mainloop()
