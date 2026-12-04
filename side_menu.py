import customtkinter as ctk
from helper_functions import helper as help


class side_menu(ctk.CTkFrame):



    def __init__(self, master, CORNER_RADIUS, colors):
        super().__init__(
            master=master,
            width=50,
            height=40,
            fg_color=colors["transparent"],
            corner_radius=CORNER_RADIUS,
        )
        self.colors = colors
        self.helpers = help(colors)
        self.buttons = {}

        self.menu_button = self.helpers.create_button(  # button that sits on the pages
            master,
            50,
            40,
            ("Libre Franklin", 24),
            "☰",
            self.colors["text"],
            self.colors["transparent"],
            CORNER_RADIUS,
        )

        self.menu_frame = ctk.CTkFrame( # main frame of the menu panel
            master=master,
            width=260,
            fg_color=colors["background"],
            border_color=colors["accent"],
            border_width=2,
        )

        column_container = ctk.CTkFrame( # container for same row objects
            master=self.menu_frame,
            fg_color=colors["transparent"]
        )
        panel_menu_button = self.helpers.create_button(  # button that sits on the actual frame of the menu
            column_container,
            50,
            40,
            ("Libre Franklin", 24),
            "☰",
            colors["text"],
            colors["transparent"],
            CORNER_RADIUS,    
        )
        menu_title = self.helpers.create_text( # title for menu
            column_container,
            50,
            40,
            colors["text"],
            ("Libre Franklin", 30),
            "Menu",
        )

        seperator = ctk.CTkFrame( # seperator, for aesthetics
            master=self.menu_frame,
            width=255,
            height=2,
            fg_color=colors["accent"],
            corner_radius=0,
        )

        panel_menu_button.configure(command=lambda: self.close_menu())

        self.menu_frame.pack_propagate(False)
        self.menu_button.place(relx=1.0, x=-10, y=10, anchor="ne")
        column_container.pack(fill="x", pady=(10,0), padx=10)

        seperator.pack(fill="x", padx=12, pady=(8,0))
        panel_menu_button.pack(side="right")
        menu_title.pack(side="left", padx=10)
        self.buttons = {}


    def open_menu(self):
        self.menu_frame.place(relx=1.0, x=0, y=0, anchor="ne", relheight=1)
        self.menu_frame.lift()

    def close_menu(self):
        self.menu_frame.place_forget()

    def add_item(self, name, text, command): # Made with AI
        btn = self.helpers.create_button(
            self.menu_frame,
            236,
            48,
            ("Libre Franklin", 18),
            text,
            self.colors["text"],
            self.colors["transparent"],
            10,
        )
        btn.configure(
            anchor="w",
            hover_color=self.colors["control"],
            border_width=2,
            border_color=self.colors["background"],
            command=lambda: (self.close_menu(), command()),
        )
        top_gap = 20 if not self.buttons else 5   #made with AI
        btn.pack(fill="x", padx=12, pady=(top_gap, 5)) #made with AI
        self.buttons[name] = btn

    def set_active(self, name): # made with AI
        for key, btn in self.buttons.items():
            btn.configure(
                border_color=(
                    self.colors["accent"]
                    if key == name
                    else self.colors["background"]
                )
            )
