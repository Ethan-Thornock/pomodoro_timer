
#IMPORT RESOURCES AS NEEDED#
#time/dt#
import time
import datetime as dt
#GUI#
import tkinter 
from tkinter import messagebox
#sound#
import winsound


#DEFINE TIME INFO#
#current time#
t_now = dt.datetime.now()
#pom time#
t_pom = 25*60
#set time delta#
delta_sec = 5*60
t_delta = dt.timedelta(0,t_pom)
#Future time at which to end pom based on t-delta#
t_fut = t_now + dt.timedelta(seconds=t_pom)
#final time, 5 min break#
t_fin = t_now + dt.timedelta(seconds=t_pom + delta_sec)


#GUI#
#hide tkinter message box#
root=tkinter.Tk()
root.withdraw()
#Start alert message-show#
messagebox.showinfo("Pomodoro Started!", "\n It is now" + t_now.strftime ("%H:%M:%S") + 
                    "hrs. \nTimer Set for 25 Minutes")
#init pom counters#
total_pomodoros = 0
breaks = 0


#MAIN POMODORO LOOP#
while True:
    t_now = dt.datetime.now()
    #pom work time#
    if t_now < t_fut:
        print("Pomodoro")
    #set break time#
    elif t_fut <= t_now <=t_fin:
        print("In Break")
        #check if this is first time for session, if so, ring timer#
        if breaks == 0:
            print("If Break")
        #sound#
            for i in range(5):
                winsound.Beep(600+i*100, 500)
        #break notification following sound, add break to counter#
        print("Break Time")
        breaks +=1
        #break finished#
    else:
        print("Finished")
        breaks = 0
        for i in range(10):
            winsound.Beep(900, 400)
            #prompt to ask if user wants another session#
        user_ans = messagebox.askyesno(
            "Pomodoro Finished!", "Would you like to start another Pomodoro?"
        )
        #if answer is tes, start another session#
        if user_ans: 
            total_pomodoros += 1
            t_now = dt.datetime.now()
            t_fut = t_now + dt.timedelta(0, t_pom)
            t_fin = t_now + dt.timedelta(0, t_pom + delta_sec)
            continue


        messagebox.showinfo(
            "Pomodoro Finished",
            f"\n You Completed" +{total_pomodoros} + "Pomodoros Today!",
        )
        break

    print("Sleeping")
    time.sleep(30)
    timenow = t_now.strftime("%H:%M:%S")


#end of program, thank you Sophia asessor, have a good day!#
