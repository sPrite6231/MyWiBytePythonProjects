import tkinter as tk

stn_pL = ["Wetzel Pretzels", 'Nike', 'Aerie', 'Garage', 'Uggs', 'Starbucks']
stn_nL = ["Macy's", 'Bath and Body Works', 'Q', 'Salt Tree', 'Uggs', 'Sephora']
stn_sL = ["Macy's", "Hollister", "Aeropostale", "American Eagle", "Aerie", "Lululemon", "UME tea"]

start_line = stn_sL
stop_line = stn_pL
all_lines = [stn_sL, stn_pL, stn_nL]
def count_stops(start, stop):
    if start == stop:
        return 0

    best = None

    for line1 in all_lines:
        if start not in line1:
            continue

        # Direct trip on the same line
        if stop in line1:
            stops = abs(line1.index(start) - line1.index(stop))
            best = stops if best is None else min(best, stops)

        # Transfer trip through any station shared by line1 and line2
        for line2 in all_lines:
            if stop not in line2:
                continue
            for transfer in set(line1) & set(line2):
                s1 = abs(line1.index(start) - line1.index(transfer))
                s2 = abs(line2.index(transfer) - line2.index(stop))
                stops = s1 + s2
                best = stops if best is None else min(best, stops)

    return best

def calculate():
    start = start_station.get()
    stop = stop_station.get()
    
    if not start or not stop:
            farelabel.configure(text ='Select both start and stop')
            return
    n_stops = count_stops(start, stop)
    fare = n_stops*5
    farelabel.configure(text = 'FARE = $'+ str(fare))


window = tk.Tk()
window.title("Livermore Outlets")
window.geometry("800x700")
window.configure(bg='Beige')

c = tk.Canvas(window, width = 550, height = 500)
c.pack()

x_s = 50
y_s = 200
d_stn = 70
r_stn = 6




def draw_metro_line(stn_list, init_pos, step, label_offset, clr):
    x_s = init_pos[0]
    y_s = init_pos[1]
    x_step = step[0]
    y_step = step[1]
    for stn in stn_list:
        if stn != stn_list[-1]:
            c.create_line(x_s, y_s, x_s + x_step, y_s+y_step, fill = clr)
        c.create_oval(x_s-r_stn, y_s-r_stn, x_s+r_stn, y_s+r_stn, fill = clr)
        c.create_text(x_s+label_offset[0], y_s+label_offset[1], text=stn, fill=clr, font=('Helvetica 6 bold'))
        x_s = x_s + x_step
        y_s = y_s + y_step


draw_metro_line(stn_sL, [50, 200], [70, 0], [0, 30], 'Forestgreen')
draw_metro_line(stn_pL, [330, 60], [0, 70], [35, 0], 'Blue')
draw_metro_line(stn_nL,[50, 200], [70, 35], [0, 30], 'Darkgreen')


all_stations = sorted(set(stn_sL + stn_pL + stn_nL))


c.create_text(50, 490, text='Start')
start_station = tk.StringVar()
drop_start = tk.OptionMenu(window, start_station, *all_stations)
drop_start.place(x=152, y=500)

c.create_text(500, 490, text='Stop')
stop_station = tk.StringVar()
drop_stop = tk.OptionMenu(window, stop_station, *all_stations)
drop_stop.place(x=602, y=500)

button = tk.Button(text="Calculate Fare", command = calculate).pack()
farelabel = tk.Label(window, text='FARE = ', font=('Helvetica 12 bold')) 
farelabel.pack()


tk.mainloop()
