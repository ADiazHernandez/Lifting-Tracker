"""

this is kind of like a library I am making so that I can reuse methods
instead of having to re-write a lot of things in each class/page.

"""

import customtkinter as ctk


class helper:

    def __init__(self, colors):
        self.colors = colors

    def box_frames(  # creates custom boxes so it can be reused.
        self,
        master,
        sizex,
        sizey,
        color,
        border_color,
        border_width,
        CORNER_RADIUS,
    ):
        box = ctk.CTkFrame(
            master=master,
            width=sizex,
            height=sizey,
            fg_color=color,
            corner_radius=CORNER_RADIUS,
            border_color=border_color,
            border_width=border_width,
        )
        box.pack_propagate(False)
        return box

    def create_button(
        self, master, sizex, sizey, font, txt, txt_color, bg_color, corner_radius
    ):
        button = ctk.CTkButton(
            master=master,
            width=sizex,
            height=sizey,
            font=font,
            text=txt,
            text_color=txt_color,
            corner_radius=corner_radius,
            fg_color=bg_color,
        )
        return button

    def create_text(
        self,
        master,
        sizex,
        sizey,
        txt_color,
        font,
        txt,
        wrapl=None,
        js=None,
        autofit=False,
        min_size=10,
    ):  # creates custom text so it can be reused.
        label_options = {}
        if wrapl is not None:
            label_options["wraplength"] = wrapl
        if js is not None:
            label_options["justify"] = js

        if autofit:
            font = self.shrink_font_to_fit(font, txt, sizex - 20, min_size)

        txt_label = ctk.CTkLabel(
            master=master,
            width=sizex,
            height=sizey,
            text_color=txt_color,
            text=txt,
            font=font,
            **label_options,
        )
        return txt_label

    def create_page_header(self, master, txt):
        header = ctk.CTkFrame(master=master, fg_color=self.colors["transparent"])
        title = self.create_text(
            header, 200, 60, self.colors["text"], ("Fredoka Medium", 40), txt
        )
        separator = (
            ctk.CTkFrame(  # creates a seperator between the title text and the boxes
                master=header,
                height=2,
                width=200,
                fg_color=self.colors["accent"],
                corner_radius=0,
            )
        )

        header.pack(fill="x", pady=(10, 0))
        title.pack(anchor="w", padx=25)
        separator.pack(fill="x")

    def create_textbox(
        self,
        master,
        sizex,
        sizey,
        txt_color,
        font,
        txt,
        autofit=False,
        min_size=10,
    ):

        if autofit:
            font = self.shrink_font_to_fit(font, txt, sizex - 20, min_size)

        box = ctk.CTkEntry(
            master=master,
            width=sizex,
            height=sizey,
            text_color=txt_color,
            font=font,
            placeholder_text=txt,
        )
        return box

    @staticmethod
    def shrink_font_to_fit(font, text, max_width, min_size=10):  # made with AI
        """Return a CTkFont shrunk until `text` fits in max_width pixels.
        `font` can be a CTkFont or a tuple like ("Candara", 40, "bold")."""
        if isinstance(font, ctk.CTkFont):
            family = font.cget("family")
            size = font.cget("size")
            weight = font.cget("weight")
            slant = font.cget("slant")
        else:  # tuple: (family, size) or (family, size, "bold italic")
            family = font[0]
            size = abs(int(font[1])) if len(font) > 1 else 12
            style = font[2] if len(font) > 2 else ""
            weight = "bold" if "bold" in style else "normal"
            slant = "italic" if "italic" in style else "roman"

        fitted = ctk.CTkFont(family=family, size=size, weight=weight, slant=slant)
        while size > min_size and fitted.measure(text) > max_width:
            size -= 1
            fitted.configure(size=size)
        return fitted

    @staticmethod
    def refresh_lifts(lifts_txt, data, total_refresh, pages, name):
        total = 0
        for lift, entries in data.items():
            label = lifts_txt[lift]
            if not entries:
                label.configure(text=f"No [{lift}] logged yet.")
            elif lift and entries:
                latest = entries[-1]["weight"]  # gets the most recent log
                previous = (
                    entries[-2]["weight"] if len(entries) > 1 else None
                )  # gets the previous entry, if there isnt one then its none.

                weight_txt = f"{latest}LBs"
                fitted_font = helper.shrink_font_to_fit(("Libre Franklin", 60), weight_txt, 200, 10)

                label.configure(text=weight_txt, font=fitted_font)
                if previous and name and (name == "dashboard"):
                    difference = latest - previous
                    shown_value = abs(difference)
                    if difference > 0:
                        pages[name].increase_txt_d[lift].configure(
                            text=f"{shown_value}lbs+ more than previous."
                        )
                    elif difference < 0:
                        pages[name].increase_txt_d[lift].configure(
                            text=f"{shown_value}lbs- less than previous."
                        )
                    else:
                        pages[name].increase_txt_d[lift].configure(
                            text=f"No change from previous."
                        )
                total += latest

        if total_refresh and pages and name:
            pages[name].total_txt.configure(text=f"{total}LBs")

    @staticmethod
    def show_refresh(name, pages, menu_widget, lifts_txt, data, total_refresh):

        for page in pages.values():
            page.pack_forget()

        helper.refresh_lifts(lifts_txt, data, total_refresh, pages, name)
        pages[name].pack(fill="both", expand=True)
        menu_widget.menu_button.lift()
        menu_widget.set_active(name)

        '''
        Everything from here and below is made with AI,
        the purpose is to perseve sizing even when window sizes change.
        '''

    @staticmethod
    def bind_window_scaling(root, content, base_width=1000, base_height=600):
        root.update_idletasks()
        widgets = []
        dropdowns = []

        def capture(widget):
            if isinstance(widget, ctk.CTkBaseClass):
                options = {
                    "width": widget.cget("width"),
                    "height": widget.cget("height"),
                }
                for option in ("corner_radius", "border_width", "wraplength"):
                    if hasattr(widget, f"_{option}"):
                        value = widget.cget(option)
                        if value is not None:
                            options[option] = value

                font = getattr(widget, "_font", None)
                if isinstance(font, ctk.CTkFont):
                    options["font"] = (font, font.cget("size"))

                manager = widget.winfo_manager()
                layout = {}
                if manager:
                    info = getattr(widget, f"{manager}_info")()
                    for option in ("padx", "ipadx", "pady", "ipady"):
                        if option in info:
                            layout[option] = info[option]
                    if manager == "place":
                        for option in ("x", "y", "width", "height"):
                            if option in info and info[option] != "":
                                layout[option] = info[option]

                grid_settings = {"rows": [], "columns": []}
                if manager == "grid" or widget.winfo_children():
                    rows, columns = widget.grid_size()
                    for index in range(rows):
                        minsize = widget.grid_rowconfigure(index)["minsize"]
                        if minsize:
                            grid_settings["rows"].append((index, minsize))
                    for index in range(columns):
                        minsize = widget.grid_columnconfigure(index)["minsize"]
                        if minsize:
                            grid_settings["columns"].append((index, minsize))

                widgets.append((widget, options, layout, grid_settings))

                if isinstance(widget, ctk.CTkOptionMenu):
                    dropdown = widget._dropdown_menu
                    font = dropdown.cget("font")
                    if isinstance(font, ctk.CTkFont):
                        dropdowns.append((dropdown, font, font.cget("size")))
                    elif isinstance(font, tuple) and len(font) >= 2:
                        dropdowns.append((dropdown, font, font[1]))

            for child in widget.winfo_children():
                capture(child)

        capture(content)

        def scale_value(value, scale):
            if isinstance(value, (tuple, list)):
                return tuple(scale_value(item, scale) for item in value)
            return round(float(value) * scale)

        resize_job = None
        last_size = (
            root.winfo_width(),
            root.winfo_height(),
            ctk.ScalingTracker.get_window_scaling(root),
        )
        last_scale = None

        def apply_scaling():
            nonlocal resize_job, last_scale
            resize_job = None
            window_scaling = ctk.ScalingTracker.get_window_scaling(root)
            window_width = root.winfo_width() / window_scaling
            window_height = root.winfo_height() / window_scaling
            scale = min(
                max(window_width, 1) / base_width,
                max(window_height, 1) / base_height,
            )
            if last_scale is not None and abs(scale - last_scale) < 0.001:
                return
            last_scale = scale

            for widget, options, layout, grid_settings in widgets:
                for option, value in options.items():
                    if option == "font":
                        font, size = value
                        font.configure(size=max(1, scale_value(size, scale)))
                    else:
                        widget.configure(**{option: scale_value(value, scale)})

                if isinstance(widget, ctk.CTkOptionMenu):
                    height = scale_value(options["height"], scale)
                    corner_radius = scale_value(options["corner_radius"], scale)
                    widget._text_label.grid_configure(
                        padx=(
                            max(
                                widget._apply_widget_scaling(corner_radius),
                                widget._apply_widget_scaling(3),
                            ),
                            max(
                                widget._apply_widget_scaling(height + 3),
                                widget._apply_widget_scaling(3),
                            ),
                        )
                    )

                manager = widget.winfo_manager()
                if manager and layout:
                    layout_options = {
                        option: scale_value(value, scale)
                        for option, value in layout.items()
                    }
                    getattr(widget, f"{manager}_configure")(**layout_options)

                for index, minsize in grid_settings["rows"]:
                    widget.grid_rowconfigure(
                        index, minsize=scale_value(minsize, scale)
                    )
                for index, minsize in grid_settings["columns"]:
                    widget.grid_columnconfigure(
                        index, minsize=scale_value(minsize, scale)
                    )

            for dropdown, font, size in dropdowns:
                scaled_size = max(1, scale_value(size, scale))
                if isinstance(font, ctk.CTkFont):
                    font.configure(size=scaled_size)
                else:
                    dropdown.configure(font=(font[0], scaled_size, *font[2:]))

        def on_configure(event):
            nonlocal resize_job, last_size
            if event.widget is root:
                size = (
                    event.width,
                    event.height,
                    ctk.ScalingTracker.get_window_scaling(root),
                )
                if size == last_size:
                    return
                last_size = size
                if resize_job is not None:
                    root.after_cancel(resize_job)
                resize_job = root.after(25, apply_scaling)

        root.bind("<Configure>", on_configure, add="+")
        root.after_idle(apply_scaling)

