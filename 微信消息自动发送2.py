import pyautogui
import pyperclip
import time
from datetime import datetime#供定时发送
import tkinter as tk#满足甲方要求，做个图形化界面
from tkinter import messagebox
from tqdm import trange,tqdm

def openWechat():
    """
    本函数仅用于打开微信
    传入值：无
    操作：打开微信
    """
    pyautogui.hotkey('ctrl', 'alt', 'w')  # 打开微信
    return 0

def findFriends(friendName):
    """
    本函数用于搜索好友
    传入值：好友名称
    操作：切换至好友聊天界面
    """
    ####判断好友名称是否为空，如果为空，那么应该是用户只勾选了复选框而没有填写get3####
    
    if friendName=='':
        return -1
    pyperclip.copy("此文本在应用时不应当出现，在findFriends函数中！！！")
    pyautogui.hotkey('ctrl', 'f')#打开搜索好友界面
    pyperclip.copy(friendName)#拷贝好友名称
    time.sleep(0.1)
    pyautogui.hotkey('ctrl', 'v')#粘贴
    time.sleep(1)
    pyautogui.press('enter')#进入好友聊天界面
    
def sendInfof(msgs,sleepTime=0.1):
    """
    本函数用于向好友发送消息
    传入值：
    msgs：列表形式！！非str！！！
    sleepTime：发送间隔时间。正常不需要更改，默认为0.1
    """
    pyperclip.copy("此文本在应用时不应当出现，在函数sendInfo中！！！")
    if type(msgs)!=type([1,2,3]):#判断是否为列表形式
        raise Exception(f"在函数sendInfo中：msgs应当是列表形式，而非{type(msgs)}")
    for msg in tqdm(msgs):
        pyperclip.copy(msg)
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')
        time.sleep(sleepTime)
    return 0
def fillNowTime():
    """
    此为tk窗口配套函数
    作用：填充get2（一个Entry,用于接受用户输入的时间）为当前时间
    """
    current_time = datetime.now().strftime("%Y,%m,%d,%H,%M,%S")
    get2.delete(0,tk.END)
    get2.insert(0,current_time)
    return 0
def guiSend():
    """
    此为tk配套函数
    作用：在用户点击执行后，发送消息
    """
    ####处理好友名称####
    friendNames=get3.get().split(";")
    root.update()
    print(states)
    counter=0
    for i in states:
        
        if i.get() is True:
            friendNames.append(texts[counter])
            print("复选框添加",counter)
        counter+=1   
    ####处理发送时间####
    sendTime=get2.get().split(",")
    if sendTime == [ '']:
        sendTime=datetime.now().strftime("%Y,%m,%d,%H,%M,%S").split(",")
              
    ####处理发送次数####
    sendCount=get5.get()
    if sendCount=='':
        sendCount=1
    try:
        sendCount=int(sendCount)
    except ValueError:
        messagebox.showerror("错误","发送次数只能是整数")
    
    ####处理消息####
    sendInfo=get1.get("1.0", "end-1c").split(";")
    ####正式开始发送####
    while True:
        root.update()
        now_time=datetime.now().strftime("%Y,%m,%d,%H,%M,%S").split(",")
        if int(now_time[0])==int(sendTime[0]) and int(now_time[1])==int(sendTime[1]) and int(now_time[2])==int(sendTime[2]) and int(now_time[3]==sendTime[3]) and int(now_time[4])==int(sendTime[4]) and abs(int(now_time[5])-int(sendTime[5]))<=2:

                openWechat()#打开微信
                print(friendNames)
                print("时间判断完成！打开微信！！")
                for friendName in friendNames:
                    ####打开好友聊天框####
                    if friendName != "":####本段代码目的见findFriends函数中的注释，我发现只在函数里加会导致严重的问题，于是就在这里加一下####
                        findFriends(friendName)
                    else:
                        continue
                    ####开始发送消息，sendInfof函数接受的是列表####
                    for i in range(sendCount):
                        sendInfof(sendInfo)
                break
if __name__=="__main__":
    root=tk.Tk()
    text1=tk.Label(text="请输入要发送的消息！以英文分号分隔！")
    get1=tk.Text(root,height=4)
    text2=tk.Label(text="请输入要发送的时间！（格式：年年年年,月月,日日,时时,分分,秒秒。记住:一位数前面加0，如果要直接发送不用填！）")
    button2=tk.Button(text="一键填充当前时间！",command=fillNowTime)
    get2=tk.Entry(root)
    text3=tk.Label(text="请输入你要发送的好友的昵称（群聊名称也行！用英文分号隔开！）")
    get3=tk.Entry(root)
    text6=tk.Label(text="你可以在这里勾选常用的好友")

    states=[tk.BooleanVar() for _ in range(5)]
    texts=["医药智能制造实名交流群","GxP读立团","验证讨论","GMP讨论交流群","计算机化系统和数据治理2群"]
    fxk1= tk.Checkbutton(root, text=texts[0], variable=states[0])
    fxk2= tk.Checkbutton(root, text=texts[1], variable=states[1])
    fxk3= tk.Checkbutton(root, text=texts[2], variable=states[2])
    fxk4= tk.Checkbutton(root, text=texts[3], variable=states[3])
    fxk5= tk.Checkbutton(root, text=texts[4], variable=states[4])  
    text5=tk.Label(text="请输入发送次数：")
    get5=tk.Entry(root)
    button1=tk.Button(root,text="生成任务！",command=guiSend)
    #db_button=tk.Button(root,text="打卡db窗口",command=openDbWindow)
    text1.pack()
    get1.pack()
    text2.pack()
    button2.pack()
    get2.pack()
    text3.pack()
    get3.pack()
    text6.pack()
    for i in range(1,6):
        exec(f"fxk{i}.pack()")#fxk代表复选框
    text5.pack()
    get5.pack()
    button1.pack()
        
    root.title("微信群发小助手")
        
    root.mainloop()
    
        
    
