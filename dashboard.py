"""
Dashboard file, seperating each different page as its own file for organization
and simplicity.

"""

import customtkinter as ctk
from helper_functions import helper


class main_page(ctk.CTkFrame):  # creates the dashboard class

    def __init__(self, master, CORNER_RADIUS, colors):  # creates the dashboard page
        super().__init__(
            master=master,
            width=800,
            height=600,
            fg_color=colors["background"],
            corner_radius=CORNER_RADIUS,
        )

        helpers = helper(colors)
        helpers.create_page_header(self, "Dashboard")

        row = ctk.CTkFrame(master=self, fg_color=colors["transparent"])
        row.grid_columnconfigure((0, 1, 2), weight=1)

        sizex, sizey = 300, 200  # size for the 3 main boxes
        compound_lift_sizex, compound_lift_sizey = (
            200,
            30,
        )  # sizes for the 3 texts in each card
        log_sizex, log_sizey = 40, 50
        row.grid_rowconfigure(  # made with AI
            1,
            minsize=round(
                (log_sizey + 10) * ctk.ScalingTracker.get_widget_scaling(self)
            ),
        )

        border_width, border_color = (
            2,
            colors["accent"],
        )  # color and width of border for the main boxes

        left_box = helpers.box_frames(
            row,
            sizex,
            sizey,
            colors["panel"],
            border_color,
            border_width,
            CORNER_RADIUS,
        )
        mid_box = helpers.box_frames(
            row,
            sizex,
            sizey,
            colors["panel"],
            border_color,
            border_width,
            CORNER_RADIUS,
        )
        right_box = helpers.box_frames(
            row,
            sizex,
            sizey,
            colors["panel"],
            border_color,
            border_width,
            CORNER_RADIUS,
        )

        squat_txt = helpers.create_text(
            left_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Fredoka Medium", 30),
            "SQUAT",
        )
        bench_txt = helpers.create_text(
            mid_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Fredoka Medium", 30),
            "BENCH",
        )
        deadlift_txt = helpers.create_text(
            right_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Fredoka Medium", 30),
            "DEADLIFT",
        )

        sq_increase_txt = helpers.create_text(
            left_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Fredoka Medium", 20),
            "",
        )
        dl_increase_txt = helpers.create_text(
            right_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Fredoka Medium", 20),
            "",
        )
        bp_increase_txt = helpers.create_text(
            mid_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Fredoka Medium", 20),
            "",
        )

        bp_weight_txt = helpers.create_text(
            mid_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Libre Franklin", 70),
            "No Bench Logged Yet.",
            220,
            "center",
            autofit=True,
        )
        sq_weight_txt = helpers.create_text(
            left_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Libre Franklin", 70),
            "No Squat Logged Yet.",
            220,
            "center",
            autofit=True,
        )
        dl_weight_txt = helpers.create_text(
            right_box,
            compound_lift_sizex,
            compound_lift_sizey,
            colors["text"],
            ("Libre Franklin", 70),
            "No Deadlift Logged Yet.",
            220,
            "center",
            autofit=True,
        )

        logsq = helpers.create_button(
            row,
            log_sizex,
            log_sizey,
            ("Libre Franklin", 20),
            "+",
            colors["text"],
            colors["control"],
            180,
        )
        logbe = helpers.create_button(
            row,
            log_sizex,
            log_sizey,
            ("Libre Franklin", 20),
            "+",
            colors["text"],
            colors["control"],
            180,
        )
        logdl = helpers.create_button(
            row,
            log_sizex,
            log_sizey,
            ("Libre Franklin", 20),
            "+",
            colors["text"],
            colors["control"],
            180,
        )

        total_frame = ctk.CTkFrame(
            master=self,
            fg_color=colors["transparent"],
        )

        total_txt = helpers.create_text(
            total_frame,
            700,
            40,
            colors["accent"],
            ("Libre Franklin", 40),
            "TOTAL WEIGHT: ",
        )
        total_weight_txt = helpers.create_text(
            total_frame,
            700,
            110,
            colors["accent"],
            ("Libre Franklin", 100),
            "Not yet available.",
        )

        row.pack(
            fill="x", padx=(30, 30), pady=30
        )  # row container for grid styled boxes
        left_box.grid(
            sticky="w", row=0, column=0
        )  # left, middle, and right box in order.
        mid_box.grid(row=0, column=1)
        right_box.grid(sticky="e", row=0, column=2)

        squat_txt.pack(anchor="c", pady=5)
        bench_txt.pack(anchor="c", pady=5)
        deadlift_txt.pack(anchor="c", pady=5)

        sq_increase_txt.pack(side="bottom", pady=(0, 10))
        bp_increase_txt.pack(side="bottom", pady=(0, 10))
        dl_increase_txt.pack(side="bottom", pady=(0, 10))

        sq_weight_txt.pack(anchor="c", pady=20)
        bp_weight_txt.pack(anchor="c", pady=20)
        dl_weight_txt.pack(anchor="c", pady=20)

        total_frame.pack(expand=True)
        total_txt.pack()
        total_weight_txt.pack()

        logsq.place(in_=left_box, relx=0.5, rely=1.0, y=10, anchor="n")
        logbe.place(in_=mid_box, relx=0.5, rely=1.0, y=10, anchor="n")
        logdl.place(in_=right_box, relx=0.5, rely=1.0, y=10, anchor="n")

        self.logsq = logsq
        self.logbe = logbe
        self.logdl = logdl

        self.increase_txt_d = {
            "Squat": sq_increase_txt,
            "Bench": bp_increase_txt,
            "Deadlift": dl_increase_txt,
        }
        self.total_txt = total_weight_txt

        self.lifts_txt = {
            "Squat": sq_weight_txt,
            "Bench": bp_weight_txt,
            "Deadlift": dl_weight_txt,
        }

