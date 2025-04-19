'''
项目总注释：
1，所有名为game_x（x是整数）的函数都是游戏函数，x是关卡编号
2，save函数用于存档操作
3，startGame函数在启动时被调用一次，使用load函数读取存档，并启动对应关卡函数
'''
import sys       #0代表正常退出
import tkinter as tk
import os
import time
import string
import threading
from rich.console import Console
from rich.text import Text
from tkinter import messagebox
import pyautogui
import pyperclip
import random
import keyboard
import webbrowser
####常量定义####
savePath="gameSaveFile.saveFile"
console = Console()
print = console.print   #注：重写print函数以方便输出彩色文字

def exit(code): #注：由于游戏的特殊性，需要重写exit函数
    input("按下回车键以退出……")
    sys.exit()   
def load(level=None):
    """
    本函数从存档文件中读取当前玩家进度，并返回一个整数
    分发时无需传入参数，如果是测试需要，请指定level参数为一个整数
    如果指定了level参数，则直接返回level,不读取存档文件
    """
    if level is None:
        if not os.path.exists(savePath):#文件不存在，用户第一次打开
            return 0
        f=open(savePath,"r")
        fileTexts=f.readlines()
        nowLevel=fileTexts[-1]
        nowLevel=int(nowLevel.split()[-1])
        return nowLevel
    else:
        return level
def startGame():
    level=load()
    if f"game_{level+1}" in globals():
        exec(f"game_{level+1}()")
    else:
        print("你已经通关全部关卡，这次是真的，等待作者继续更新吧")
def save(level):
    if not os.path.exists(savePath):    #文件不存在
        f=open(savePath,"w")
        f.close()
    f=open(savePath,"a")
    f.write(f"{time.time()}: player pass level {level}\n")
    f.close()
def game_1():
    print("作者附身系统：章节1：初入江湖开始")
    print("你好，请立刻退出本程序，因为这个游戏并没有做完")
    time.sleep(0.7)
    while True:
        player_choice=input("要退出吗？输入yes或者no：")
        if player_choice not in ["yes" ,"no"]:
            print("嘿，别乱玩！！")
            continue
        if player_choice == "yes":
            print("游戏结束，别再打开这个游戏了！！！")
            exit(0)
        if player_choice == "no":
            print("好吧，其实这个游戏有点内容，请输入a，然后通关")
            player_input=input()
            if player_input == "a":
                print("好了，你通关了，再见，别再打开本程序了")
                save(level = 1)
                exit(0)
            else:
                print("好吧，你都不想通关，算了再见")
                exit(0)
            exit(0)
def game_2():
    print(f"不是，你怎么又打开这个游戏了！！！！说了关掉这个游戏，然后删除这个程序，最后把什么{savePath}也删掉！！！")
    time.sleep(30)
    print("不是你怎么还在？？？？？？？？？快关游戏！！！")
    time.sleep(10)
    print("666再陪你玩会儿吧。这关规则变了，输入b才能过关，过关了赶紧把游戏删了！！！永远别再打开")
    player_input=input()
    if player_input=="b":
        print("过关")
        exit(0)
    if player_input == "a":
        print("说了输入b！！")
        save(level = 2)
        exit(0)
def game_3():
    if not os.path.exists("config.cfg"):###文件不存在，假提醒用户创建文件
        print("游戏缺少必备的config.cfg，请检查游戏是否安装完成！！！")
        exit(0)
    else:
        print("有了这个文件我还是不想运行，我今天就不运行了，有本事把电脑砸了啊")
        save(level = 3)
        exit(0)
def game_4():
    print("我知道我一遍一遍增加你的逆反心理，反而会导致你想继续玩下去，所以，我决定，我——————直接退出，恭喜过关")
    print("作者附身系统：章节1：初入江湖通关！")
    save(level = 4)
    exit(0)

def game_5():
    print("作者附身系统：章节2：你的键盘和电脑是你的吗？开始")
    print("你怎么还在玩？真的是执着啊，那就来吧。")
    print("按下a过关，并关闭你的电脑；按下b失败")
    player_input=input()
    if player_input=="a":
        import os
        save(level = 5)
        os.system("shutdown /s /t 30")
        exit(0)
    else:
        exit(0)
def game_6():
    print("你懂的")
    player_choice=input()
    if player_choice=="a":
        pyautogui.hotkey('ctrl', 'alt', 'w')
        pyautogui.hotkey('ctrl', 'f')
        pyperclip.copy("群聊")
        time.sleep(0.1)
        pyautogui.hotkey('ctrl', 'v')#粘贴
        time.sleep(1)
        pyautogui.press('enter')#进入好友聊天界面
        pyperclip.copy("你好！我是我！你是谁")#让玩家社死
        pyautogui.hotkey('ctrl', 'v')
        pyautogui.press('enter')
        time.sleep(0.1)
        save(level = 6)
        exit(0)
    else:
        exit(0)
def game_7():
    print("再也不见")
    pyautogui.hotkey('alt', 'f4')
    time.sleep(0.3)
    pyautogui.hotkey('enter')##关闭命令行窗口，阻止用户过关
    time.sleep(0.5)
    save(level=7)
    
    exit(0)
def game_8():
    print("这关规则也是十分简单，还是输入a就可以了")
    
    def pyautoguiPress():
        time.sleep(0.3)
        pyautogui.press('b')##帮助用户输入b
        pyautogui.hotkey('enter')
        pyautogui.hotkey('enter')#两次回车，防止用户开中文输入法逃过一劫
    pyautoguiPressTh=threading.Thread(target=pyautoguiPress)
    pyautoguiPressTh.start()
    player_input=input()
    if player_input == 'a':
        print("作者附身系统：章节2：你的键盘和电脑是你的吗？结束")
        save(level = 8)
        exit(0)
    else:
        print("叫你输入a,你输入其它的干啥呢？")
        exit(0)
def game_9():
    print("作者附身系统：章节3：初识图（陷）形（阱）化")
    root=tk.Tk()
    def check():
        if get1.get()=="a":
            save(level = 9)
            messagebox.showerror("？！","你在输入什么？？？")
            root.destroy()
            exit(0)
        else:
            
            messagebox.showerror("？！","你在输入什么？？？")
            root.destroy()
            exit(0)
    messagebox.showerror("？！","作者附身系统：咱们怎么来到这里了？")
    messagebox.showerror("？！","作者附身系统：不过，你的目标还是输入a过关")
    get1=tk.Entry(root,show="b")
    get1.pack()
    
    button1=tk.Button(root,text="提交",command=check)
    button1.pack()
    root.geometry("10x20")##隐藏提交按钮
    root.mainloop()
def game_10():
    root=tk.Tk()
    def lose():
        messagebox.showerror("哈哈","被我骗了吧，假按钮！")
        root.destroy()
        exit(0)
    def win():#真按钮按下去不给提示默默过关
        messagebox.showerror("哈哈","被我骗了吧，假按钮！")
        save(level = 10)
        root.destroy()
        exit(0)
    messagebox.showerror("作者附身系统","哦，我们是进入了按钮的海洋吗？好像只有一个真按钮啊")
    flag=False
    for i in range(9):#一共十个按钮，只有一个真按钮
        if random.randint(1,10) == 5 and flag is False:#确定只有一个真按钮
            button=tk.Button(root,text="我是真按钮",command=win)
            flag=True
        else:
            button=tk.Button(root,text="我是真按钮",command=lose)
        
        button.pack()
    if flag is False:#什么倒霉蛋啊
        button=tk.Button(root,text="我是真按钮",command=win)
        flag=True
    else:
        button=tk.Button(root,text="我是真按钮",command=lose)
        
    root.mainloop()
def game_11():
    root = tk.Tk()
    global pc
    pc=0
    def point():
        global pc
        pc += 1
        if pc == 50:
            messagebox.showerror("恭喜", "你已经点50下了")
        elif pc == 150:
            messagebox.showerror("恭喜", "你已经点150下了")
            messagebox.showerror("但是", "程序出了亿点bug")
            messagebox.showerror("所以", "你没法通关~~")
        elif pc > 150:
            time.sleep(1)
            root.update()
            for i in range(pc - 150):
                time.sleep(0.01)
            messagebox.showerror("可恶", "你怎么还在点啊")
    messagebox.showerror("提示", "本关规则：点击150次按钮")
    button = tk.Button(root, text="点击我！！", command=point)
    button.pack()
    def pressCheck(event):
        if event.name == 'a':
            print("哎呀，竟然被你发现隐藏过关方法了！")
            print("章节3：初识图（陷）形（阱）化结束")
            save(level=11)
            keyboard.unhook_all()
            root.after(0, root.destroy)
            exit(0)
    keyboard.on_press(pressCheck)
    root.mainloop()
def game_12():
    '''单元：快捷键，用keyboard库绑定快捷键'''
    print("章节3：快（慢）捷键与网络的奇妙碰撞")
    print("简单的一关，按下ctrl+alt+shift+b即可过关")
    def on_hotkey_liar():
        webbrowser.open("https://www.bilibili.com/video/BV1he4y1w7wB/?spm_id_from=333.337.search-card.all.click&vd_source=0fb9675678829eb006f7e63057fe6bce")
    def real_pass():
        save(level=12)
        webbrowser.open("https://www.bilibili.com/video/BV1dJ4m1J7Gg/?spm_id_from=333.337.search-card.all.click&vd_source=0fb9675678829eb006f7e63057fe6bce")
        exit(0)
    def 原神启动():
        webbrowser.open(r"https://ys.mihoyo.com/?utm_source=backup307&from_channel=backup307#/")
    def pvz启动():
        webbrowser.open(r"www.pvz.moe")
    def 和平精英启动():
        webbrowser.open(r"https://gp.qq.com/web202411/index.html?tab=0")
    def 我爱马千程():
        webbrowser.open(r"https://space.bilibili.com/3546847664671166?spm_id_from=333.788.0.0")
        
    keyboard.add_hotkey('ctrl+alt+shift+b', on_hotkey_liar)
    keyboard.add_hotkey('ctrl+alt+shift+a', real_pass)
    ####彩蛋####
    keyboard.add_hotkey('ctrl+y+s+q+d', 原神启动)
    keyboard.add_hotkey('ctrl+p+v+z', pvz启动)
    keyboard.add_hotkey('ctrl+h+p+j+y', 和平精英启动)
    ####意义不明,防伪####
    keyboard.add_hotkey('ctrl+i+l+o+v+e+m+q+c', 我爱马千程)
def game_13():
    print("这一关无论如何都过不了，放弃吧")
    global pg, count, now
    pg = False
    count = 0
    now = "G"

    def f():
        global pg
        pg = True
        print("诶别急别急，我告诉你如何通关！！")
        webbrowser.open(r"https://cn.bing.com/search?q=%E8%87%AA%E5%B2%90%E5%B1%B1%E5%85%AD%E8%BF%9B%E5%85%AD%E9%80%80")

    def g():
        global count, now
        if pg and now == "G":
            now = "E"
            count += 1
            if count == 12:
                save(level=13)
                webbrowser.open("https://www.bilibili.com/video/BV1dJ4m1J7Gg/?spm_id_from=333.337.search-card.all.click&vd_source=0fb9675678829eb006f7e63057fe6bce")
                exit(0)
    def e():
        global count, now
        if pg and now == "E":
            now = "G"
            count += 1
            if count == 12:
                save(level=13)
                webbrowser.open("https://www.bilibili.com/video/BV1dJ4m1J7Gg/?spm_id_from=333.337.search-card.all.click&vd_source=0fb9675678829eb006f7e63057fe6bce")

    try:
        keyboard.add_hotkey('ctrl+c', f)
        keyboard.add_hotkey('ctrl+g', g)
        keyboard.add_hotkey('ctrl+e', e)
        keyboard.wait()
    except:
        print("",end="")
def game_14():
    global ts
    ts=False
    def debugOn():
        print(ts)
        if ts:
            def passL():
                save(level = 14)
                webbrowser.open("https://www.bilibili.com/video/BV1GJ411x7h7/?vd_source=0fb9675678829eb006f7e63057fe6bce")
                exit(0)
            root=tk.Tk()
            errButton=tk.Button(text="一键过关",command=raiseErr)
            passButton=tk.Button(text="删除存档",command=passL)
            errButton.pack()
            passButton.pack()
            root.mainloop()
    def raiseErr():
        raise Exception("User stops the program by keyboard")
    def howOpenDebugInPVZ():
        global ts
        ts=True
        webbrowser.open(r"https://www.bilibili.com/video/BV1jA411W7rJ/?spm_id_from=333.337.search-card.all.click&vd_source=0fb9675678829eb006f7e63057fe6bce")
    print("这一关无论如何都过不了，放弃吧")
    keyboard.add_hotkey('ctrl+c',raiseErr)
    keyboard.add_hotkey('ctrl+shift+?',howOpenDebugInPVZ)#提示用户按照类似pvz的方法打开调试者模式
    keyboard.add_hotkey('ctrl+x+h+t+q+l',debugOn)
    keyboard.wait()
    

startGame()
                
            
