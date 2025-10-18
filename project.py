import tkinter as tk
import pandas as pd
from  tkinter import ttk, messagebox
#Initialize a dataframe
report_df=pd.DataFrame(columns=['Name','Maths','Science','English','Total','Average','Grade'])
#grade logic
def calculate_grade(avg):
    if avg>=90:
        return 'A+'
    elif avg>=80:
        return 'A'
    elif avg>=70:
        return 'B'
    elif avg>=60:
        return 'C'
    else:
        return 'F'

#submit function
def submit():
    try:
        name=name_entry.get()
        maths=int(maths_entry.get())
        science=int(science_entry.get())
        english=int(english_entry.get())
        total=maths+science+english
        avg=total/3
        grade=calculate_grade(avg)
        #add to dataframe
        global report_df
        report_df = pd.concat([report_df, pd.DataFrame([[name, maths, science, english, total, avg, grade]],
                                                       columns=report_df.columns)], ignore_index=True)

        #update treeview
        tree.insert('','end',values=(name,maths,science,english,total,avg,grade))
        #clear entries
        name_entry.delete(0,'end')
        maths_entry.delete(0,'end')
        science_entry.delete(0,'end')
        english_entry.delete(0,'end')
    except ValueError:
        messagebox.showerror('Error','Please enter valid values')
#Save to CSV File
def save_csv():
    report_df.to_csv('report.csv',index=False)
    messagebox.showinfo('Saved','Report saved successfully')
#Gui setup
root=tk.Tk()
root.title('Student Report card generator')
root.geometry('800x600')
root.configure(bg='#f2f2f2')
#Input frame
input_frame=tk.Frame(root,bg='#f2f2f2')
input_frame.pack(pady=20)
tk.Label(input_frame,text='Name',bg='#f2f2f2').grid(row=0,column=0,padx=10,pady=10)
name_entry=tk.Entry(input_frame)
name_entry.grid(row=0,column=1,padx=10,pady=10)

tk.Label(input_frame,text='Maths',bg='#f2f2f2').grid(row=1,column=0,padx=10,pady=10)
maths_entry=tk.Entry(input_frame)
maths_entry.grid(row=1,column=1,padx=10,pady=10)

tk.Label(input_frame,text='Science',bg='#f2f2f2').grid(row=2,column=0,padx=10,pady=10)
science_entry=tk.Entry(input_frame)
science_entry.grid(row=2,column=1,padx=10,pady=10)

tk.Label(input_frame,text='English',bg='#f2f2f2').grid(row=3,column=0,padx=10,pady=10)
english_entry=tk.Entry(input_frame)
english_entry.grid(row=3,column=1,padx=10,pady=10)

submit_button=tk.Button(input_frame,text='Generate Report',command=submit)
submit_button.grid(row=4,column=0,padx=10,pady=10)

save_btn=tk.Button(input_frame,text='Save Report',command=save_csv)
save_btn.grid(row=4,column=1,padx=10,pady=10)
#treeview for report
columns=['Name','Maths','Science','English','Total','Average','Grade']
tree=ttk.Treeview(root,columns=columns,show='headings')
for col in columns:
    tree.heading(col,text=col)
tree.pack(pady=20)

root.mainloop()