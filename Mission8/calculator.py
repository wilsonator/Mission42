import customtkinter


#global variable for the overall expression
expression = ""

def button_callback(key):
    #update expression with the clicked buttons and use configure to change the text in the window
    global expression
    expression += key
    expressionLabel.configure(text=expression)

def equal():
    #calculate the entire expression and update the expression label with the result
    global expression
    try:
        result = str(eval(expression))
        expressionLabel.configure(text=result)
        #wrap the result in parantheses for PEMDAS
        expression = "(" + expression + ")"
    except:
        #if a calculation is impossible throw N/A and then clear the output
        expressionLabel.configure(text="N/A, error :(")
        expression = ""

def clear():
    #if clear button is hit, reset expression to blank and update label to blank
    global expression
    expression = ""
    expressionLabel.configure(text="")


app = customtkinter.CTk()
app.geometry("600x250")

#create a label for the expression that spans 3 of the 4 columns to keep it centered
expressionLabel = customtkinter.CTkLabel(app, text=expression, font=("Helvetica",15))
expressionLabel.grid(column=0, row=0, columnspan=3)

#render the clear button on the same row as the expression we are caculating
buttonClear = customtkinter.CTkButton(app, text="Clr",  command=lambda: clear())
buttonClear.grid(column=3, row=0, padx=5, pady=5)  


#number buttons - first row and the plus button
button1 = customtkinter.CTkButton(app, text="1",  command=lambda: button_callback("1"))
button1.grid(column=0, row=1, padx=5, pady=5)

button2 = customtkinter.CTkButton(app, text="2",  command=lambda: button_callback("2"))
button2.grid(column=1, row=1, padx=5, pady=5)

button3 = customtkinter.CTkButton(app, text="3",  command=lambda: button_callback("3"))
button3.grid(column=2, row=1, padx=5, pady=5)

buttonPlus = customtkinter.CTkButton(app, text="+", command=lambda: button_callback("+"))
buttonPlus.grid(column=3, row=1, padx=5, pady=5)



#2nd row of buttons
button4 = customtkinter.CTkButton(app, text="4",  command=lambda: button_callback("4"))
button4.grid(column=0, row=2, padx=5, pady=5)

button5 = customtkinter.CTkButton(app, text="5",  command=lambda: button_callback("5"))
button5.grid(column=1, row=2, padx=5, pady=5)


button6 = customtkinter.CTkButton(app, text="6",  command=lambda: button_callback("6"))
button6.grid(column=2, row=2, padx=5, pady=5)


buttonMinus = customtkinter.CTkButton(app, text="-",  command=lambda: button_callback("-"))
buttonMinus.grid(column=3, row=2, padx=5, pady=5)


#3rd of buttons
button7 = customtkinter.CTkButton(app, text="7",  command=lambda: button_callback("7"))
button7.grid(column=0, row=3, padx=5, pady=5)


button8 = customtkinter.CTkButton(app, text="8",  command=lambda: button_callback("8"))
button8.grid(column=1, row=3, padx=5, pady=5)


button9 = customtkinter.CTkButton(app, text="9",  command=lambda: button_callback("9"))
button9.grid(column=2, row=3, padx=5, pady=5)

buttonDivide = customtkinter.CTkButton(app, text="/",  command=lambda: button_callback("/"))
buttonDivide.grid(column=3, row=3, padx=5, pady=5)



#final row of buttons
button0 = customtkinter.CTkButton(app, text="0",  command=lambda: button_callback("0"))
button0.grid(column=0, row=4, padx=5, pady=5)


buttondot = customtkinter.CTkButton(app, text=".",  command=lambda: button_callback("."))
buttondot.grid(column=1, row=4, padx=5, pady=5)


buttonEquals = customtkinter.CTkButton(app, text="=",  command=lambda: equal())
buttonEquals.grid(column=2, row=4, padx=5, pady=5)

buttonTimes = customtkinter.CTkButton(app, text="*",  command=lambda: button_callback("*"))
buttonTimes.grid(column=3, row=4, padx=5, pady=5)





app.mainloop()
