class Widget():
   
    def __init__(self,title,  x ,y):
   
        self.title = title
        self.x = y
        self.y = x
    def info(self):
        print(f"Název widgetu: {self.title}")
        print(f"Souřadnice: ({self.x}, {self.y})")
class Button(Widget):
    def __init__(self, title, x, y, is_clicked):
        super().__init__(title, x, y)
        self.is_clicked = is_clicked

    def registr(self):
        if self.is_clicked:
            print("Jste registrováni.")

obj = Button("tlacitko", 10, -2, False)
ans = input("Chcete se zaregistrovat? (ano/ne)")
if ans == "ano":
    obj.registr()
elif ans == "ne":
    print("Škoda!")