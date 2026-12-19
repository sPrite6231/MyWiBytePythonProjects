import tkinter as tk

window = tk.Tk()
window.title("Calculator")
window.geometry("336x336")
window.resizable(0, 0)


expr_label = tk.Label(window, text = "", bg = 'grey', width=36, height=3, borderwidth=3, relief = 'ridge', anchor=tk.E)
expr_label.grid(column=0, row=0, columnspan=4)

entr_Label = tk.Label(window, text='', bg='grey',
                    font=("Arial bold", 15),
                    width=26, height=3,
                    borderwidth=3, relief='ridge', anchor=tk.E)
entr_Label.grid(column=0, row=1, columnspan=4)


def press_num(num):
    #read back the text and update

    text_in_box = entr_Label.cget("text")
    entr_Label.configure(text = text_in_box + str(num))

def press_op(operator):
    text_in_box = entr_Label.cget("text")
    text_in_expr = expr_label.cget("text")
    expr_label.configure(text=text_in_expr + text_in_box + operator)
    entr_Label.configure(text='')

def press_C():
  expr_label.configure(text = '')
  entr_Label.configure(text = '')

def press_eq():
    text_in_box = entr_Label.cget("text")
    text_in_expr = expr_label.cget("text")
    expression = text_in_expr + text_in_box
    expr_label.configure(text=expression + "=")
    try:
        result = eval(text_in_expr + text_in_box)
        entr_Label.configure(text=str(result))
    except ZeroDivisionError:
        entr_Label.configure(text='Division by 0')
    except:
        entr_Label.configure(text='Error!')


brow=3
bcol=0

#place the numbers

num_list = [['  7  ', '  8  ', '  9  '], ['  4  ', '  5  ', '  6  '], ['  1  ', '  2  ', '  3  '], ['  X  ', '  X  ', '  .  ']]


for kk in range(len(num_list)):
    for jj in range(len(num_list[0])):
        if num_list[kk][jj].strip()!= 'X':
            tk.Button(text=num_list[kk][jj], fg='black', bg='beige', command=lambda x=kk, y=jj: press_num(num_list[x][y].strip())).grid(row=kk + brow, column = jj + bcol, sticky=tk.NSEW)

br=2
bc=0

#place the operators

op_list=['  /  ', '  *  ', '  -  ', '  +  ']

for kk in range(len(op_list)):
    tk.Button(text=op_list[kk], fg='black', bg='brown', command=lambda x=kk:press_op(op_list[x].strip())).grid(row=br, column=kk+bc, sticky=tk.NSEW)

tk.Button(text='**', fg='black', bg='brown', command=lambda:press_op('**')).grid(row=3, column=3, rowspan=1, sticky=tk.NSEW)
tk.Button(text='C', fg='black', bg='skyblue', command=press_C).grid(row=4, column=3, rowspan=1, sticky=tk.NSEW)
tk.Button(text='=', fg='black', bg='skyblue', command=press_eq).grid(row=6, column=3, rowspan=1, sticky=tk.NSEW)
tk.Button(text='0', fg='black', bg='beige', command=lambda:press_num(0)).grid(row=6, column=0, columnspan=2, sticky=tk.NSEW)


    

tk.mainloop()
