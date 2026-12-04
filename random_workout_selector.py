import customtkinter as ctk
from helper_functions import helper as help
from workout_library import EXERCISES
import random


class random_workout_selector(ctk.CTkFrame):
    def __init__(self, master, CORNER_RADIUS, colors):
        super().__init__(
            master=master,
            width=800,
            height=600,
            fg_color=colors["background"],
            corner_radius=CORNER_RADIUS,
        )
        helper = help(colors)
        helper.create_page_header(self, "Random Workout Selector")

        main_box = helper.box_frames(
            self,
            700,
            475,
            colors["background"],
            colors["accent"],
            2,
            CORNER_RADIUS,
        )

        main_box_title = helper.create_text(
            main_box,
            300,
            30,
            colors["text"],
            ("Fredoka Medium", 20),
            "Select a category and quantity to generate a random workout.",
        )

        container1 = ctk.CTkFrame(main_box, fg_color=colors["transparent"])
        container2 = ctk.CTkFrame(main_box, fg_color=colors["transparent"])

        category_txt = helper.create_text(
            container1,
            50,
            50,
            colors["text"],
            ("Fredoka Medium", 35),
            "Category: ",
        )
        self.selected_category = "Any"
        category_selector = ctk.CTkOptionMenu(
            container1,
            values=["Any","Legs", "Arms", "Chest", "Back", "Core"],
            command=self.select_category,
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
        category_selector._dropdown_menu.configure(min_character_width=42)

        quantity_txt = helper.create_text(
            container2,
            50,
            50,
            colors["text"],
            ("Fredoka Medium", 35),
            "Quantity: ",
        )

        self.selected_quantity = "6"
        quantity_selector = ctk.CTkOptionMenu(
            container2,
            values=["6","5","4","3","2","1",],
            command=self.select_quantity,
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
        quantity_selector._dropdown_menu.configure(min_character_width=45)

        generate_button = helper.create_button(
            main_box,
            200,
            35,
            ("Fredoka Medium", 35),
            "Generate workout",
            colors["text"],
            colors["accent_hover"],
            CORNER_RADIUS,
        )
        generate_button.configure(command=self.generate_workout)

        box_row_container1 = ctk.CTkFrame(main_box, fg_color=colors["transparent"])
        box_row_container2 = ctk.CTkFrame(main_box, fg_color=colors["transparent"])

        main_box.pack(anchor="c", pady=25)
        main_box_title.pack(side="top", pady=(15, 0))
        container1.pack(side="top", pady=(10, 0), padx=15, fill="x")
        category_txt.pack(side="left", padx=(20, 0))
        category_selector.pack(side="right", padx=(0, 20))
        container2.pack(side="top", pady=(10, 0), padx=15, fill="x")
        quantity_txt.pack(side="left", padx=(20, 0))
        quantity_selector.pack(side="right", padx=(0, 20))
        generate_button.pack(side="top", pady=10)
        box_row_container1.pack(side="top", pady=10, padx=20, fill="x")
        box_row_container2.pack(side="top", pady=10, padx=20, fill="x")

        self.workout_boxes = {
            1: [],
            2: [],
        }

        for row in range(1, 3):
            col = 0
            while col < 3:
                col += 1
                container = box_row_container1 if row == 1 else box_row_container2
                box = helper.box_frames(
                    container,
                    195,
                    95,
                    colors["background"],
                    colors["accent"],
                    2,
                    CORNER_RADIUS,
                )
                category_txt = helper.create_text(
                    box,
                    100,
                    30,
                    colors["text"],
                    ("Fredoka Medium", 20),
                    "",
                    autofit=True,
                )
                workout_text = helper.create_text(
                    box,
                    170,
                    35,
                    colors["text"],
                    ("Fredoka Medium", 25),
                    "",
                    autofit=True,
                )
                set_text = helper.create_text(
                    box,
                    100,
                    15,
                    colors["text"],
                    ("Fredoka Medium", 15),
                    "",
                    autofit=True,
                )
                box.pack(side="left", padx=12)
                category_txt.pack(side="top", pady=(5,0))
                workout_text.pack(anchor="c")
                set_text.pack(side="bottom", pady= (0,5))

                self.workout_boxes[row].append(
                    {
                        "category_text": category_txt,
                        "workout_text": workout_text,
                        "sets_text": set_text,
                    }
                )

    def obtain_category(self, workout):
        for category, lift in EXERCISES.items():
            if workout in lift:
                return category

    def clear_boxes(self):
        boxes = self.workout_boxes
        for _ , v in boxes.items():
            for items in v:
                items["category_text"].configure(text="")
                items["workout_text"].configure(text="")
                items["sets_text"].configure(text="")

    def generate_workout(self):
        category = self.selected_category
        workout_quantity = int(self.selected_quantity)
        boxes = self.workout_boxes
        library = EXERCISES
        library_selection = library[category] if category != "Any" else []

        self.clear_boxes() # clears all the boxes before implamenting anything

        if category == "Any":
            for _ , v in library.items():
                for item in v:
                    library_selection.append(item)
        repeated = 0
        workouts = random.sample(library_selection, workout_quantity)
        for _, d in boxes.items():
            for item in d:
                box = item
                sets = random.randint(1,4)
                reps = random.randint(1,12)
                workout = workouts[repeated].title()
                fitted_workout_font = help.shrink_font_to_fit(("Fredoka Medium", 25), workout, 150, 10)
                found_category = self.obtain_category(workout.lower())
                box["category_text"].configure(text=f"Category: {found_category}")
                box["workout_text"].configure(text=workout,font=fitted_workout_font)
                box["sets_text"].configure(text=f"{sets}x{reps}")
                
                repeated += 1
                if repeated >= workout_quantity:
                     return

            
    def select_category(self, item):
        self.selected_category = item

    def select_quantity(self, item):
        self.selected_quantity = item
