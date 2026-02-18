import tkinter as tk
root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("400x300")

board_frame = tk.Frame(root)
board_frame.place(relx=0.5, rely=0.5, anchor="center")


#function for buttonclick
def on_click(row,col):
    print(f"Clicked block:{row},{col}")

#creating 3 rows and 3 columns of buttons
for row in range(3):
    for col in range(3):
        button=tk.Button(
            board_frame,
            text="",
            width=10,
            height=4,
            command=lambda r=row, c=col: on_click(r,c)
        )
        button.grid(row=row, column=col, padx=5, pady=5)

root.mainloop()
