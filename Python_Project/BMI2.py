import tkinter as tk
from tkinter import ttk, Toplevel
from PIL import Image, ImageTk

class BMICalculatorApp: 
    def __init__(self, root):
        self.root = root
        self.root.title("BMI CALCULATOR")
        self.root.geometry("950x600")
        self.root.configure(bg="#FDEFF9")
        self.root.resizable(False, False)

        # ----------------------------
        # Load avatars
        # ----------------------------
        self.base_width = 180
        self.base_height = 350

        self.male_img = Image.open("character.png")
        self.female_img = Image.open("female2.png")
        self.base_img = self.male_img

        self.current_scaled_height = self.base_height

        # ----------------------------
        # Left Frame: Ruler + Avatar
        # ----------------------------
        self.left_frame = tk.Frame(root, bg="#FDEFF9")
        self.left_frame.pack(side="left", padx=10, pady=10, fill="y")

        # Ruler canvas
        self.ruler_canvas = tk.Canvas(self.left_frame, width=90, height=450, bg="#FDEFF9", highlightthickness=0)
        self.ruler_canvas.pack(side="left", padx=(5, 15))
        self.floor_y = 430
        self.draw_ruler()
        self.height_pointer = self.ruler_canvas.create_line(0, 0, 50, 0, width=3, fill="#FF0000")

        # Avatar canvas
        self.avatar_canvas = tk.Canvas(self.left_frame, width=200, height=450, bg="#FDEFF9", highlightthickness=0)
        self.avatar_canvas.pack(side="left", padx=5)
        self.avatar_img_holder = self.avatar_canvas.create_image(100, self.floor_y, anchor="s")
        self.display_avatar()

        # ----------------------------
        # Right Frame
        # ----------------------------
        self.right_frame = tk.Frame(root, bg="#FDEFF9")
        self.right_frame.pack(side="left", padx=10, pady=10, fill="both", expand=True)

        # Heading
        heading_label = tk.Label(self.right_frame, text="BMI CALCULATOR", font=("Segoe UI", 24, "bold"), bg="#FDEFF9")
        heading_label.pack(pady=10)

        # ----------------------------
        # Cards: Height, Weight
        # ----------------------------
        cards_frame = tk.Frame(self.right_frame, bg="#FDEFF9")
        cards_frame.pack(pady=5)

        # Height card
        self.height_card_canvas = tk.Canvas(cards_frame, width=140, height=120, bg="#FDEFF9", highlightthickness=0)
        self.height_card_canvas.grid(row=0, column=0, padx=15, pady=5)
        self.create_rounded_rect(self.height_card_canvas, 5, 5, 135, 115, 20, fill="white", outline="#ccc", shadow=True)
        self.height_card_canvas.create_text(70, 20, text="Height (cm)", font=("Segoe UI", 11), fill="#333")

        self.height_var = tk.DoubleVar(value=170)
        self.height_scale = ttk.Scale(self.height_card_canvas, from_=90, to=220, orient='horizontal',
                                      length=110, variable=self.height_var, command=self.on_height_weight_change)
        self.height_card_canvas.create_window(70, 60, window=self.height_scale)

        self.height_value_label = tk.Label(self.height_card_canvas, text=f"{self.height_var.get():.0f}",
                                           font=("Segoe UI", 10, "bold"), bg="white")
        self.height_card_canvas.create_window(70, 95, window=self.height_value_label)

        # Weight card
        self.weight_card_canvas = tk.Canvas(cards_frame, width=140, height=120, bg="#FDEFF9", highlightthickness=0)
        self.weight_card_canvas.grid(row=0, column=1, padx=15, pady=5)
        self.create_rounded_rect(self.weight_card_canvas, 5, 5, 135, 115, 20, fill="white", outline="#ccc", shadow=True)
        self.weight_card_canvas.create_text(70, 20, text="Weight (kg)", font=("Segoe UI", 11), fill="#333")

        self.weight_var = tk.DoubleVar(value=60)
        self.weight_scale = ttk.Scale(self.weight_card_canvas, from_=20, to=200, orient='horizontal',
                                      length=110, variable=self.weight_var, command=self.on_height_weight_change)
        self.weight_card_canvas.create_window(70, 60, window=self.weight_scale)

        self.weight_value_label = tk.Label(self.weight_card_canvas, text=f"{self.weight_var.get():.0f}",
                                           font=("Segoe UI", 10, "bold"), bg="white")
        self.weight_card_canvas.create_window(70, 95, window=self.weight_value_label)

        # Ideal weight card
        self.ideal_weight_canvas = tk.Canvas(self.right_frame, width=320, height=60, bg="#FDEFF9", highlightthickness=0)
        self.ideal_weight_canvas.pack(pady=10)
        self.create_rounded_rect(self.ideal_weight_canvas, 5, 5, 315, 55, 20, fill="white", outline="#ccc", shadow=True)
        self.ideal_weight_label = tk.Label(self.ideal_weight_canvas, text="Ideal Weight: 0.0",
                                           font=("Segoe UI", 16, "bold"), bg="white")
        self.ideal_weight_canvas.create_window(160, 30, window=self.ideal_weight_label)

        # Male/Female toggle (center)
        self.gender_var = tk.StringVar(value="male")
        gender_frame = tk.Frame(self.right_frame, bg="#FDEFF9")
        gender_frame.pack(pady=5)
        ttk.Radiobutton(gender_frame, text="Male", value="male", variable=self.gender_var,
                        command=self.change_avatar).pack(side="left", padx=10)
        ttk.Radiobutton(gender_frame, text="Female", value="female", variable=self.gender_var,
                        command=self.change_avatar).pack(side="left", padx=10)

        # BMI label
        self.bmi_label = tk.Label(self.right_frame, text="0.0", font=("Segoe UI", 40, "bold"), bg="#FDEFF9")
        self.bmi_label.pack(pady=10)

        # Status label
        self.status_label = tk.Label(self.right_frame, text="Normal", font=("Segoe UI", 20), bg="#FDEFF9")
        self.status_label.pack(pady=5)

        # BMI Bar
        self.bmi_bar_canvas = tk.Canvas(self.right_frame, width=300, height=35, bg="#FFFFFF", highlightthickness=0)
        self.bmi_bar_canvas.pack(pady=10)
        self.bmi_bar_canvas.create_rectangle(0, 0, 80, 35, fill="#A8D8FF")     # Underweight
        self.bmi_bar_canvas.create_rectangle(80, 0, 160, 35, fill="#A8FFA8")    # Normal
        self.bmi_bar_canvas.create_rectangle(160, 0, 240, 35, fill="#FFD580")   # Overweight
        self.bmi_bar_canvas.create_rectangle(240, 0, 300, 35, fill="#FF6A6A")   # Obese
        self.marker = self.bmi_bar_canvas.create_line(0, 0, 0, 35, width=4, fill="#000000")

        # View Report
        ttk.Button(self.right_frame, text="View Report", command=self.show_report).pack(pady=10)

        # Initial Display
        self.update_display()

    # ----------------------------
    # Ruler
    # ----------------------------
    def draw_ruler(self):
        self.ruler_canvas.delete("all")
        y_start = 20
        y_end = 430
        height_px = y_end - y_start
        px_per_cm = height_px / 220

        for cm in range(0, 221, 10):
            y = y_end - cm * px_per_cm
            # Tick line
            self.ruler_canvas.create_line(20, y, 50, y, fill="#666666", width=2)
            # Number slightly right of tick for spacing
            self.ruler_canvas.create_text(55, y, text=str(cm), anchor="w", font=("Segoe UI", 9, "bold"))

    # ----------------------------
    # Avatar
    # ----------------------------
    def change_avatar(self):
        self.base_img = self.male_img if self.gender_var.get() == "male" else self.female_img
        self.display_avatar()

    def display_avatar(self):
        h = self.current_scaled_height
        orig_w, orig_h = self.base_img.size
        w = int(orig_w * h / orig_h)
        img = self.base_img.resize((w, h), Image.LANCZOS)
        tk_img = ImageTk.PhotoImage(img)
        self.avatar_canvas.image = tk_img
        self.avatar_canvas.itemconfig(self.avatar_img_holder, image=tk_img)
        self.avatar_canvas.coords(self.avatar_img_holder, 100, self.floor_y)

    # ----------------------------
    # Rounded rectangle with shadow
    # ----------------------------
    def create_rounded_rect(self, canvas, x1, y1, x2, y2, r=25, **kwargs):
        points = [
            x1+r, y1,
            x2-r, y1,
            x2, y1, x2, y1+r,
            x2, y2-r,
            x2, y2, x2-r, y2,
            x1+r, y2,
            x1, y2, x1, y2-r,
            x1, y1+r,
            x1, y1
        ]
        if kwargs.pop("shadow", False):
            canvas.create_polygon([p+2 if i%2==0 else p+2 for i,p in enumerate(points)], fill="#aaa", smooth=True)
        canvas.create_polygon(points, **kwargs, smooth=True)

    # ----------------------------
    # Height/Weight change
    # ----------------------------
    def on_height_weight_change(self, _=None):
        self.height_value_label.config(text=f"{self.height_var.get():.0f}")
        self.weight_value_label.config(text=f"{self.weight_var.get():.0f}")
        self.update_display()

    # ----------------------------
    # Animate BMI marker
    # ----------------------------
    def animate_bmi_marker(self, target_x):
        current_coords = self.bmi_bar_canvas.coords(self.marker)
        if not current_coords:
            return
        current_x = current_coords[0]

        steps = 10
        delta = (target_x - current_x) / steps

        def step(i):
            if i > steps:
                self.bmi_bar_canvas.coords(self.marker, target_x, 0, target_x, 35)
                return
            new_x = current_x + delta * i
            self.bmi_bar_canvas.coords(self.marker, new_x, 0, new_x, 35)
            self.root.after(15, lambda: step(i + 1))

        step(1)

    # ----------------------------
    # Update Display
    # ----------------------------
    def update_display(self):
        height = self.height_var.get()
        weight = self.weight_var.get()
        bmi = weight / ((height / 100) ** 2)

        # Status based on actual BMI
        if bmi < 18.5:
            status = "Underweight"
        elif 18.5 <= bmi < 25:
            status = "Normal"
        elif 25 <= bmi < 30:
            status = "Overweight"
        else:
            status = "Obese"
        self.status_label.config(text=status)
        self.bmi_label.config(text=f"{bmi:.1f}")

        # BMI marker X-position
        bmi_clamped = max(10, min(bmi, 40))
        x = int((bmi_clamped - 10) / 30 * 300)
        self.animate_bmi_marker(x)

        # Height pointer on ruler
        y_start = 20
        y_end = 430
        px_per_cm = (y_end - y_start) / 220
        y = y_end - height * px_per_cm
        self.ruler_canvas.coords(self.height_pointer, 0, y, 50, y)

        # Ideal weight
        ideal_weight = 22 * (height/100)**2
        self.ideal_weight_label.config(text=f"Ideal Weight: {ideal_weight:.1f} kg")

        # Avatar height
        new_height = int(self.base_height * (height / 170))
        self.current_scaled_height = new_height
        self.display_avatar()

    # ----------------------------
    # Show Report
    # ----------------------------
    def show_report(self):
        height = self.height_var.get()
        weight = self.weight_var.get()
        bmi = weight / ((height / 100) ** 2)

        # Status based on actual BMI
        if bmi < 18.5:
            status = "Underweight"
            msg = "You are below the healthy weight range."
        elif 18.5 <= bmi < 25:
            status = "Normal"
            msg = "You are in the healthy weight range!"
        elif 25 <= bmi < 30:
            status = "Overweight"
            msg = "You are above the healthy weight range."
        else:
            status = "Obese"
            msg = "Your weight is significantly above the healthy range."

        report = Toplevel(self.root)
        report.title("BMI Report")
        report.geometry("350x250")
        tk.Label(report, text="BMI REPORT", font=("Segoe UI", 18, "bold")).pack(pady=10)
        tk.Label(report, text=f"Height: {height:.1f} cm").pack()
        tk.Label(report, text=f"Weight: {weight:.1f} kg").pack()
        tk.Label(report, text=f"BMI: {bmi:.1f}", font=("Segoe UI", 14, "bold")).pack(pady=10)
        tk.Label(report, text=f"Category: {status}", font=("Segoe UI", 14)).pack()
        tk.Label(report, text=msg, wraplength=300, justify="center").pack(pady=10)


# ----------------------------
# Run App
# ----------------------------
root = tk.Tk()
app = BMICalculatorApp(root)
root.mainloop()
