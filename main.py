"""
Angel Diaz Hernandez
1430 Final Project

Creation:
This is an app that focuses on tracking your 3 primary lifts,
Squat, Bench, Deadlift.

it allows you to check your total, gives you rough estimates on your PR's when
providing a set, reps, and weight.

note: everything I labeled as 'made with AI' or along the lines of that, it is stuff AI made 
that I did not modify. Everything that is not labeled that way was either written by me or found/generated
but modified heavily by me.

If i put the label on a function, it means that the entire function was generated with no modifications.

I know I probably went overboard on the type of coding I should do for a beginner class but I want to
showcase what capabilities I have and the love for code that I have.
"""

import customtkinter as ctk
from dashboard import main_page
from helper_functions import helper as help
from compound_lifts_log import compound_lifts_logging as cll
from one_rep_max_calc import one_rep_max_page as orm_page
from random_workout_selector import random_workout_selector as random_page
from side_menu import side_menu as menu
from data import DATA
import os


# created these color constants because I realized I 
# resused a lot and it got annoying copying and pasting


LOADED_DATA = DATA
BACKGROUND_COLOR = "#0F0F16"
PANEL_COLOR = "#161621"
ACCENT_COLOR = "#D37F00"
TEXT_COLOR = "#FFFFFF"
CONTROL_COLOR = "#262626"
ACCENT_HOVER_COLOR = "#B66D00"
CONTROL_HOVER_COLOR = "#3A3A45"
TRANSPARENT_COLOR = "transparent"

COLORS = {
    "background": BACKGROUND_COLOR,
    "panel": PANEL_COLOR,
    "accent": ACCENT_COLOR,
    "text": TEXT_COLOR,
    "control": CONTROL_COLOR,
    "accent_hover": ACCENT_HOVER_COLOR,
    "control_hover": CONTROL_HOVER_COLOR,
    "transparent": TRANSPARENT_COLOR,
}

CORNER_RADIUS = 15
BASE_DIR = os.path.dirname(os.path.abspath(__file__))#AI generated

def main():
    load_fonts()
    app = ctk.CTk(
    fg_color=BACKGROUND_COLOR
    
)
    helper = help(COLORS)
    app.geometry("1000x600")
    app.title("Lift Tracker")
    app.after(250, lambda: app.iconbitmap(os.path.join(BASE_DIR, "icon.ico"))) # AI generated

    content = ctk.CTkFrame(
        app, width=1000, height=600, fg_color=BACKGROUND_COLOR, corner_radius=0
    )
    content.pack_propagate(False)
    content.place(relx=0.5, rely=0.5, anchor="center")

    dashboard_page = main_page(content, CORNER_RADIUS, COLORS)
    menu_widget = menu(content, CORNER_RADIUS, COLORS)
    compound_lifts_page = cll(content, CORNER_RADIUS, COLORS)
    orm_calc_page = orm_page(content, CORNER_RADIUS, COLORS)
    random_workout = random_page(content, CORNER_RADIUS, COLORS)

    pages = { 
        "dashboard": dashboard_page,
        "estimate": orm_calc_page,
        "log": compound_lifts_page,
        "random": random_workout,
    }

    def show_lift_log(lift):
        compound_lifts_page.lift_txt.configure(text=f"[{lift}]")
        compound_lifts_page.lift = lift
        compound_lifts_page.txt_box.delete(0, "end")
        compound_lifts_page.txt_box.configure(placeholder_text="Enter a valid amount.")
        for page in pages.values():
            page.pack_forget()
        compound_lifts_page.pack(fill="both", expand=True)
        menu_widget.menu_button.lift()

    def show_dashboard():
        for page in pages.values():
            page.pack_forget()
        dashboard_page.pack(fill="both", expand=True)

    menu_widget.add_item(
        "dashboard",
        "Dashboard",
        lambda: helper.show_refresh(
            "dashboard", pages, menu_widget, dashboard_page.lifts_txt, DATA, False,
        ),
    )
    menu_widget.add_item(
        "estimate",
        "Estimated 1RM",
        lambda: helper.show_refresh(
            "estimate", pages, menu_widget, dashboard_page.lifts_txt, DATA, False,
        ),
    )
    menu_widget.add_item(
        "random",
        "Random Workout",
        lambda: helper.show_refresh(
            "random", pages, menu_widget, dashboard_page.lifts_txt, DATA, False,
        ),
    )
    compound_lifts_page.save.configure(
        command=lambda: compound_lifts_page.save_lift(
            pages, menu_widget, dashboard_page.lifts_txt, DATA, True,
        )
    )

    orm_calc_page.save_button.configure(
        command= lambda: orm_calc_page.save_lift_to_dash(
            dashboard_page.lifts_txt, DATA, True, pages, "dashboard", menu_widget,
        )
    )

    helper.show_refresh(
        "dashboard", pages, menu_widget, dashboard_page.lifts_txt, DATA, True,
    )

    helper.bind_window_scaling(app, content) # AI generated line

    dashboard_page.logsq.configure(command=lambda: show_lift_log("Squat"))
    dashboard_page.logbe.configure(command=lambda: show_lift_log("Bench"))
    dashboard_page.logdl.configure(command=lambda: show_lift_log("Deadlift"))
    menu_widget.menu_button.configure(command=lambda: menu_widget.open_menu())
    compound_lifts_page.cancel.configure(command=show_dashboard)

    show_dashboard()

    app.mainloop()

def load_fonts(): # AI generated
    font_folder = os.path.join(BASE_DIR, "fonts")

    for root, dirs, files in os.walk(font_folder):
        for font in files:
            if font.endswith(".ttf"):
                ctk.FontManager.load_font(os.path.join(root, font))

if __name__ == "__main__":
    main()