"""
This page is for the main lifts and for the user to track them,
only squat, bench, and deadlift are available to log in this.
Other workout log options are available in a different page.

"""

import customtkinter as ctk
from helper_functions import helper as help
from data import save_formatted

class compound_lifts_logging(ctk.CTkFrame):
    
    def __init__(self, master, CORNER_RADIUS, colors):
        super().__init__(
            master=master,
            width=800,
            height=600,
            fg_color=colors["background"],
            corner_radius=CORNER_RADIUS,
        )
        helper = help(colors)

        main_box = helper.box_frames(
            self,
            500,
            300,
            colors["panel"],
            colors["accent"],
            2,
            CORNER_RADIUS,
        )
        header_row = ctk.CTkFrame(
            main_box, fg_color=colors["transparent"]
        )
        box_header = helper.create_text(
            header_row,
            70,
            50,
            colors["text"],
            ("Fredoka Medium", 25),
            "ONE REP MAX (LB)",
        )
        lift_txt = helper.create_text(
            header_row,
            50,
            50,
            colors["text"],
            ("Fredoka Medium", 20),
            "[N/A]",
        )

        text_box = helper.create_textbox(
            main_box,
            650,
            75,
            colors["accent"],
            ("Fredoka Medium", 40),
            "Enter a valid amount.",
            True,
        )

        info_txt = helper.create_text(
            main_box,
            450,
            50,
            colors["text"],
            ("Fredoka Medium", 20),
            "Not sure what your 1RM could be? Check the 1RM estimation page!",
            autofit=True,
        )

        container = ctk.CTkFrame(self, fg_color=colors["transparent"])
        cancel_button = helper.create_button(
            container,
            200,
            35,
            ("Fredoka Medium", 30),
            "Cancel",
            colors["text"],
            colors["control"],
            CORNER_RADIUS,
        )
        save_button = helper.create_button(
            container,
            200,
            35,
            ("Fredoka Medium", 30),
            "Save",
            colors["text"],
            colors["accent"],
            CORNER_RADIUS,
        )
        helper.create_page_header(self, "Compound Lifts Logger")

        header_row.pack(fill="x", padx=20, pady=(10, 0))
        container.pack(side="bottom", anchor="c", pady=(0,100))

        main_box.pack(anchor="c", pady=(50, 0))
        lift_txt.pack(side="right")
        box_header.pack(side="left")
        text_box.pack(side="top", pady=(70, 0), padx=50)
        info_txt.pack(side="bottom", pady=(0, 30))
        cancel_button.pack(side="left", padx=(0,12))
        save_button.pack(side="right")

        self.save = save_button
        self.cancel = cancel_button
        self.lift_txt = lift_txt
        self.txt_box = text_box

    def is_int(self):
        try:
            int(self.txt_box.get())
            return True
        except ValueError:
            return False

    def save_lift(self, pages, menu_widget, lifts_txt, data, total_refresh):
        selected_lift = self.lift
        print(f"attemped was sent to save to: [{selected_lift}] list.") #mainly set here for debugging purposes

        if self.is_int():
            weight = int(self.txt_box.get())
            if weight > 0:
                save_formatted(selected_lift, weight)
                self.pack_forget()
                help.show_refresh("dashboard", pages, menu_widget, lifts_txt, data, total_refresh)
                print(f"successfully saved data to: [{selected_lift}] list.")
                self.txt_box.delete(0, "end")
            else: # this else is for the number quantity check.
                print("entered value is not bigger than 0.")
                self.txt_box.delete(0,"end")

        else: # this else if for the int value check.
            print("Value entered can not be casted into an integer.")
            self.txt_box.delete(0,"end")

        

        

       