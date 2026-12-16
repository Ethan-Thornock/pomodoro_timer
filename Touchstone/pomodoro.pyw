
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
t_delta = dt.timedelta(0,t_pom)
#Future time at which to end pom based on t-delta#
t_fut = t_now+t_delta
#break timer#
delta_sec = 5*50
#final time, 5 min break#
t_fin = t_now+dt.timedelta(0,t_pom+delta_sec)

#GUI#
#hide tkinter message box#
root=tkinter.TK()
root.withdraw()
#Start alert message-show#
messagebox.showinfo("Pomodoro Started!", "\n It is now" + t_now.strftime ("%H:%M:%S") + 
                    "hrs. \nTimer Set for 25 Minutes")
#init pom counters#
total_pomodoros = 0
breaks = 0


#MAIN POMODORO LOOP#
while True:
    #pom work time#
    if t_now < t_fut:
        print("Pomodoro")
    #set break time#
    elif t_fut <= t_now <=t_fin:
    #check if this is first time for session, if so, ring timer#
        print("In Break")
        if breaks == 0:
            print("If Break")
        #sound#
        for i in range(5):
            winsound.beep((i+100),700)
    #break notification following sound#
    print("Break Time")
    #add break to counter#
    breaks +=1


#POMODORO AND BREAK FINISHED, CHECK IF READY FOR ANOTHER LOOP#
#finished option#
    else:
    print("Finished")
    #pom finished, breaks reset#
    breaks = 0
    #audio notification for break finish#
    for i in range(10):
        winsound.Beep((1+100),500)
    #prompt user for additional loop#
    user_ans = messagebox.askyesno("Pomodoro Finished!", "Would you like to start another Pomodoro?")
    total_pomodoros +=1
    if user_ans == True:
        #begin another pom due to yes answer#
        t_now = dt.datetime.now()
        t_fut = t_now + dt.timedelta(0,t_pom)
        t_fin = t_now + dt.timedelta(0,t_pom+delta_sec)
        continue
    #user does not wish to continue#
    elif user_ans == False:
        #display user stats#
        messagebox.showinfo("Pomodoro Finished", "\n You Completed"
                            +str(total_pomodoros)+ "Pomodoros Today!")
        break
    #check every 30 seconds, update current time#
print("Sleeping")
time.sleep(30)
t_now= dt.datetime.now()
timenow= t_now.strftime("%H:%M:%S")


#end of program, thank you Sophia assesor, have a good day!#
