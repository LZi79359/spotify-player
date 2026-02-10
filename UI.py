import customtkinter
import requests
from io import BytesIO
from PIL import Image
import functions

UPDATE_INTERVAL = 2500 
BOTTOM_BAR_HEIGHT = 120


class App(customtkinter.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # window setup
        customtkinter.set_appearance_mode("dark")
        self.title("Spotify Player")

        self.update_idletasks()
        self.w = self.winfo_screenwidth()
        self.h = self.winfo_screenheight()

        self.geometry(f"{self.w}x{self.h}+0+0")
        self.overrideredirect(True)
        self.configure(fg_color="black")

        # image setup
        self.image_frame = customtkinter.CTkFrame(
            self,
            fg_color="black",
            corner_radius=0,
            width=self.w,
            height=self.h - BOTTOM_BAR_HEIGHT
        )
        self.image_frame.place(x=0, y=0)

        self.bg_image_label = customtkinter.CTkLabel(
            self.image_frame,
            text="",
            fg_color="black",
            width=self.w,
            height=self.h - BOTTOM_BAR_HEIGHT
        )
        self.bg_image_label.place(relx=0.5, rely=0.5, anchor="center")

        # bottom bar
        self.bottom_bar = customtkinter.CTkFrame(
            self,
            fg_color="black",
            corner_radius=0,
            width=self.w,
            height=BOTTOM_BAR_HEIGHT
        )
        self.bottom_bar.place(x=0, y=self.h - BOTTOM_BAR_HEIGHT)

        # text inside bottom bar
        self.song_label = customtkinter.CTkLabel(
            self.bottom_bar,
            text="",
            font=("Arial", 32, "bold"),
            text_color="white",
            fg_color="black"
        )
        self.song_label.pack(anchor="w", padx=20, pady=(16, 0))

        self.artist_label = customtkinter.CTkLabel(
            self.bottom_bar,
            text="",
            font=("Arial", 22),
            text_color="white",
            fg_color="black"
        )
        self.artist_label.pack(anchor="w", padx=20)

        # start updating
        self.update_track()

    # get screen size
    def get_aspect_size(self, img_w, img_h):
        available_h = self.h - BOTTOM_BAR_HEIGHT
        screen_ratio = self.w / available_h
        img_ratio = img_w / img_h

        if img_ratio > screen_ratio:
            new_w = self.w
            new_h = int(self.w / img_ratio)
        else:
            new_h = available_h
            new_w = int(available_h * img_ratio)

        return new_w, new_h

    # getting track information
    def update_track(self):
        track = functions.UpdateTrack()

        if track:
            song_name, song_artists, song_album_image = track

            self.song_label.configure(text=song_name)
            self.artist_label.configure(text=song_artists)

            try:
                response = requests.get(song_album_image)
                image = Image.open(BytesIO(response.content))

                new_size = self.get_aspect_size(image.width, image.height)

                self.ctk_image = customtkinter.CTkImage(
                    light_image=image,
                    dark_image=image,
                    size=new_size
                )

                self.bg_image_label.configure(image=self.ctk_image)

            except Exception as e:
                print("Error loading album art:", e)

        # repeate update every x ammount of seconds according to UPDATE_INTERVAL
        self.after(UPDATE_INTERVAL, self.update_track)

# run
if __name__ == "__main__":
    app = App()
    app.mainloop()
