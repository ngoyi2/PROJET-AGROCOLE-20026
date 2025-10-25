import threading
import time
import customtkinter as ctk


class Maferme(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("500x700")
        self.configure(fg_color='gray20')
        self.title("Maferme")

        labela = ctk.CTkLabel(self,fg_color="red",width=400,font=('Times new roman',20), bg_color="white",
                              text="WELCOME TO MY FERME APPLICATION FRIENDS")
        labela.place(x= 5, y=10)

        def aniation():
            x = 0

            while True:
                  time.sleep(0.1)
                  x +=5
                  if x == 500:
                     x = 5
                  labela.place_configure(x=x)

        threading.Thread(target=lambda: aniation()).start()

if __name__ == '__main__':
   root= Maferme()

   root.mainloop()


