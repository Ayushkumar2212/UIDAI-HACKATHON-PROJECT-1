from tkinter import *
from tkinter import filedialog
import os

# ================== ROOT ==================
root = Tk()
root.title("Aadhaar Suvidha Kendra")
root.geometry("1000x750")

# ================== HEADING ==================
Label(root, text="AADHAAR SUVIDHA KENDRA",
      fg="red", font=("Arial", 18, "bold")).pack(pady=10)

# ================== STEP 1 : FILE UPLOAD ==================
Label(root, text="Step 1: Upload 3 ZIP Files",
      fg="blue", font=("Arial", 14)).pack(pady=5)

# 👉 TEXT BOX (WRITING AREA)
text_area = Text(root, height=10, width=110, font=("Arial", 11))
text_area.pack(pady=8)

uploaded_files = []

def read_file(file_no):
    file_path = filedialog.askopenfilename(
        title=f"Select ZIP File {file_no}",
        filetypes=[("ZIP Files", "*.zip")]
    )
    if file_path:
        filename = os.path.basename(file_path)
        uploaded_files.append(filename)

        text_area.insert(END, f"File {file_no} Uploaded:\n")
        text_area.insert(END, f"{filename}\n")
        text_area.insert(END, "-" * 90 + "\n")

# ================== BUTTONS ==================
btn_frame = Frame(root)
btn_frame.pack(pady=10)

Button(btn_frame, text="Upload Biometric ZIP",
       bg="lightgreen", font=("Arial", 11, "bold"),
       command=lambda: read_file(1)).grid(row=0, column=0, padx=10)

Button(btn_frame, text="Upload Demographic ZIP",
       bg="lightgreen", font=("Arial", 11, "bold"),
       command=lambda: read_file(2)).grid(row=0, column=1, padx=10)

Button(btn_frame, text="Upload Enrolment ZIP",
       bg="lightgreen", font=("Arial", 11, "bold"),
       command=lambda: read_file(3)).grid(row=0, column=2, padx=10)

# ================== ANALYSIS DATA ==================
age_updates = {
    "0-5": 120, "6-17": 450, "18-30": 900,
    "31-45": 700, "46-60": 300, "60+": 150
}

reason_updates = {
    "Biometric Update": 800,
    "Address Change": 500,
    "Name Correction": 200,
    "DOB Correction": 150
}

region_updates = {
    "Bihar": 650, "Delhi": 400,
    "UP": 720, "Maharashtra": 300
}

# ================== STEP INFO ==================
Label(root,
      text="Press 1: Official Aadhaar Service Charges\n"+\
                                  "Press 2: Max Age Group Updation\n"+\
                                           "Press 3: Max Reason Updation\n"+\
                                             "Press 4: Max Region Updation\n"+\
                                              "Press 5: Comparison Report\n",
      fg="purple", font=("Arial", 12, "bold")).pack(pady=15)

output_frame = Frame(root)
output_frame.pack(pady=10)

# ================== KEYBOARD HANDLER ==================
def show_output(event):
    key = event.char

    for w in output_frame.winfo_children():
        w.destroy()

    if key == '1':
        Label(output_frame, text="Official Aadhaar Service Charges",
              fg="green", font=("Arial", 16, "bold")).pack(pady=5)
        charges = [
            "• Aadhaar Enrolment (New): FREE",
            "• Mandatory Biometric Update (Age 5 & 15): FREE",
            "• Demographic Update: FREE",
            "• Biometric Update: ₹75",
            "• Document Update: ₹75",
            "• Aadhaar PVC Card: ₹75"
        ]
        for c in charges:
            Label(output_frame, text=c, font=("Arial", 12)).pack(anchor="w")

    elif key == '2':
        max_age = max(age_updates, key=age_updates.get)
        Label(output_frame, text="Max Age Group Updation",
              fg="blue", font=("Arial", 16, "bold")).pack()
        Label(output_frame,
              text=f"{max_age} → {age_updates[max_age]} updates",
              font=("Arial", 13)).pack(pady=5)

    elif key == '3':
        max_reason = max(reason_updates, key=reason_updates.get)
        Label(output_frame, text="Maximum Reason for Updation",
              fg="blue", font=("Arial", 16, "bold")).pack()
        Label(output_frame,
              text=f"{max_reason} → {reason_updates[max_reason]} updates",
              font=("Arial", 13)).pack(pady=5)

    elif key == '4':
        max_region = max(region_updates, key=region_updates.get)
        Label(output_frame, text="Maximum Region Updation",
              fg="blue", font=("Arial", 16, "bold")).pack()
        Label(output_frame,
              text=f"{max_region} → {region_updates[max_region]} updates",
              font=("Arial", 13)).pack(pady=5)

    elif key == '5':
        Label(output_frame, text="Comparison Report",
              fg="purple", font=("Arial", 16, "bold")).pack(pady=5)

        Label(output_frame, text="Age-wise:",
              font=("Arial", 13, "bold")).pack(anchor="w")
    for k, v in age_updates.items():
            Label(output_frame, text=f"{k} : {v}",
                  font=("Arial", 12)).pack(anchor="w")

            Label(output_frame, text="\nRegion-wise:",  
              font=("Arial", 13, "bold")).pack(anchor="w")
    for k, v in region_updates.items():
            Label(output_frame, text=f"{k} : {v}",
                  font=("Arial", 12)).pack(anchor="w")

root.bind("<Key>", show_output)
root.mainloop()
