'''
This page is what calculates the 1rm, main function is to find your estimated one rep max.
The second functionality of this is being able to save that result to the dashboard.
'''

import customtkinter as ctk
from helper_functions import helper as help
from data import save_formatted

FORMULAS = {
    "epley":    lambda w, r: w * (1 + r / 30),
    "brzycki":  lambda w, r: w * 36 / (37 - r),
    "lombardi": lambda w, r: w * r ** 0.10,
    "oconnor":  lambda w, r: w * (1 + 0.025 * r),
}

class one_rep_max_page(ctk.CTkFrame):
    def __init__(self, master, CORNER_RADIUS, colors):
        super().__init__(
            master=master,
            width=800,
            height=600,
            fg_color=colors["background"],
            corner_radius=CORNER_RADIUS,
        )
        helper = help(colors)

        helper.create_page_header(self, "1RM Estimate Calculator")
        main_box = helper.box_frames(
            self,
            600,
            500,
            colors["background"],
            colors["accent"],
            2,
            CORNER_RADIUS,
        )

        box_title = helper.create_text(
            main_box,
            500,
            50,
            colors["text"],
            ("Libre Franklin", 50),
            "Please select workout, and enter weight and reps.",
            autofit=True
        )

        container1 = ctk.CTkFrame(main_box, fg_color=colors["transparent"])
        container2 = ctk.CTkFrame(main_box, fg_color=colors["transparent"])
        container3 = ctk.CTkFrame(main_box, fg_color=colors["transparent"])
        container4 = ctk.CTkFrame(main_box, fg_color=colors["transparent"])
        #dropdown box for selecting workout
        self.selected_lift = "Bench"# AI Generated from like 41-61, there are some slight modifications made by me.
        self.lift_selector = ctk.CTkOptionMenu(
            container1,
            values=["Bench", "Squat", "Deadlift"],
            command=self._select_lift,
            width=300,
            height=45,
            dynamic_resizing=False,
            anchor="w",
            fg_color=colors["control"],
            button_color=colors["accent"],
            button_hover_color=colors["accent_hover"],
            dropdown_fg_color=colors["panel"],
            dropdown_hover_color=colors["accent"],
            text_color=colors["text"],
            font=("Fredoka Medium", 20),
            dropdown_font=("Fredoka Medium", 20),
            corner_radius=CORNER_RADIUS,
        )
        self.lift_selector._dropdown_menu.configure(min_character_width=42)
        self.lift_selector.set(self.selected_lift)

        main_box.pack(anchor="c", pady=(25,0))
        box_title.pack(side="top", pady=(10,0))

        container1_title = helper.create_text(
            container1,
            50,
            50,
            colors["text"],
            ("Fredoka Medium", 35),
            "Workout:",
        )
        #dropdown box for selecting formulas
        self.selected_equation = "epley"
        self.equation_selector = ctk.CTkOptionMenu( # same as the previous AI generated code, but this was modified more.
                    container2,
                    values=["epley", "brzycki", "lombardi", "oconnor"],
                    command=self._select_equation,
                    width=300,
                    height=45,
                    dynamic_resizing=False,
                    anchor="w",
                    fg_color=colors["control"],
                    button_color=colors["accent"],
                    button_hover_color=colors["accent_hover"],
                    dropdown_fg_color=colors["panel"],
                    dropdown_hover_color=colors["accent"],
                    text_color=colors["text"],
                    font=("Fredoka Medium", 20),
                    dropdown_font=("Fredoka Medium", 20),
                    corner_radius=CORNER_RADIUS,
                )
        self.equation_selector._dropdown_menu.configure(min_character_width=42)
        self.equation_selector.set(self.selected_equation)

        container2_title = helper.create_text(
             container2,
             50,
             50,
             colors["text"],
             ("Fredoka Medium", 35),
             "Equation:"
        )

        weight_textbox = helper.create_textbox(
            container3,
            300,
            45,
            colors["text"],
            ("Fredoka Medium", 35),
            "Enter weight here.",
        )
        weight_title = helper.create_text(
            container3,
            50,
            50,
            colors["text"],
            ("Fredoka Medium", 35),
            "Weight:",
        )

        reps_textbox = helper.create_textbox(
            container4,
            300,
            45,
            colors["text"],
            ("Fredoka Medium", 35),
            "Enter reps here.",
        )
        reps_title = helper.create_text(
            container4,
            50,
            50,
            colors["text"],
            ("Fredoka Medium", 35),
            "Reps:",
        )

        estimate_text = helper.create_text(
             main_box,
             100,
             30,
             colors["text"],
             ("Fredoka Medium", 35),
             "Enter weight and reps (1-12)",
        )

        button_row = ctk.CTkFrame(
            main_box,
            width=360,
            height=50,
            fg_color=colors["transparent"],
        )
        button_row.pack_propagate(False)

        calculate_button = helper.create_button(
            button_row,
            190,
            40,
            ("Fredoka Medium", 25),
            "Calculate 1RM",
            colors["text"],
            colors["accent"],
            CORNER_RADIUS,
        )
        calculate_button.configure(command=lambda:self.calc_1rm(False))
        save_lift_button = helper.create_button(
            button_row,
            150,
            40,
            ("Fredoka Medium", 25),
            "Save Lift",
            colors["text"],
            colors["control"],
            CORNER_RADIUS,
        )
        save_lift_button.configure(
            border_width=2,
            border_color=colors["accent"],
            hover_color=colors["control_hover"],
        )
        calculate_button.configure(hover_color=colors["accent_hover"])

        container1.pack(fill="x", side="top", pady=(30,0), padx=15)
        container2.pack(fill="x", side="top", pady=(15,0), padx=15)
        container3.pack(fill="x", side="top", pady=(15,0), padx=15)
        container4.pack(fill="x", side="top", pady=(15,0), padx=15)

        self.lift_selector.pack(side="right", padx=(0,15))
        container1_title.pack(side="left", padx=(15,0))
        self.equation_selector.pack(side="right", padx=(0,15))
        container2_title.pack(side="left", padx=(15,0))
        weight_textbox.pack(side="right", padx=(0,15))
        weight_title.pack(side="left", padx=(15,0))
        reps_textbox.pack(side="right", padx=(0,15))
        reps_title.pack(side="left", padx=(15,0))

        estimate_text.pack(side="bottom", pady=(0,40))
        button_row.pack(side="bottom", pady=(0,10))
        calculate_button.place(x=0, y=5)
        save_lift_button.place(x=200, y=5)
        button_row.lift()

        self.calc_button = calculate_button
        self.save_button = save_lift_button
        self.weight_box = weight_textbox
        self.reps_box = reps_textbox
        self.estimate_txt = estimate_text

    def _select_lift(self, lift):
        self.selected_lift = lift

    def _select_equation(self, equation):
        self.selected_equation = equation

    def is_int(self, txt_box):
        try:
            int(txt_box.get())
            return True
        except ValueError:
            return False

    def save_lift_to_dash(self, lifts_txt, data, total_refresh, pages, name, menu_widget):
        calc_value = self.calc_1rm(True) 
        if calc_value:
            lift = self.lift_selector.get()
            
            save_formatted(lift, calc_value)
            help.show_refresh(name, pages, menu_widget, lifts_txt, data, total_refresh)
            
            self.weight_box.delete(0, "end")
            self.reps_box.delete(0, "end")
        



    def calc_1rm(self, return_value):
        weight_box_check = self.is_int(self.weight_box)
        rep_box_check = self.is_int(self.reps_box)

        if weight_box_check and rep_box_check: # checks if they can be casted to int
            weight_val = int(self.weight_box.get())
            rep_val = int(self.reps_box.get())
            selected_equation = self.equation_selector.get()

            if rep_val > 12 or weight_val < 0 or weight_val < 1: # the reason for this is pretty much what the print says
                self.estimate_txt.configure(text="Enter weight and reps (1-12)")
                print("Equations become unreliable after 12 reps and do not work with negative numbers.")
                return None
            
            if rep_val == 1:
                self.estimate_txt.configure(text=f"Estimated 1RM: {weight_val}LBs")
            elif rep_val > 1:
                calculated_val = int(FORMULAS[selected_equation](weight_val, rep_val))
                self.estimate_txt.configure(text=f"Estimated 1RM: {calculated_val}LBs")
            else:
                print("Rep value entered is not a valid number.")
            
            if return_value:
                if rep_val == 1:
                    return weight_val
                elif rep_val > 1:
                    calculated_val = int(FORMULAS[selected_equation](weight_val, rep_val))
                    return calculated_val
        else:
            self.estimate_txt.configure(text="Enter weight and reps (1-12)")
            print("weight and or rep values are not a valid input.")
            


            
        
        