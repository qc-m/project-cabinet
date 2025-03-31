import os
import tkinter as tk
from tkinter import messagebox,font
import random
__author__= "Qiancheng Ma"
saveFilePath="英语生词复习.txt"
global allWords
allWords=[]

def saveDataToFile(data):
    '''
    data:一个二维列表，形如[["中文","Chinese"],["英文","English"]]
    '''
    f=open(saveFilePath,mode='w',encoding="utf-8")
    for d in data:
        f.write(str(d[0]))
        f.write("%")
        f.write(str(d[1]))
        f.write("\n")
    f.close()
    return
def loadDataFromFile(filePath=saveFilePath):
    '''
    无需传入任何参数
    返回值：一个二维列表（注意不是字典）
    形如[["中文","Chinese"],["英文","English"]]
    '''
    if not os.path.exists(filePath):
        #文件不存在
        return list()
    else:
        allWords=[]
        f=open(saveFilePath,mode="r",encoding="utf-8")
        for line in list(f.readlines()):
            line=line.strip().split("%")
            chinese=line[0]
            english=line[1]
            allWords.append([chinese,english])
        f.close()
        return allWords
def enterWord():
    def enterWordFunc():
        global allWords
        allWords.append([chEntry.get(),enEntry.get()])
        saveDataToFile(allWords)
        messagebox.showinfo("单词录入成功！","单词录入成功！")
    enterWordRoot=tk.Tk()
    enterWordRoot.title("生词录入")
    tipText1=tk.Label(master=enterWordRoot,text="在此输入英文：")
    enEntry=tk.Entry(master=enterWordRoot,width=20)
    tipText2=tk.Label(master=enterWordRoot,text="在此输入中文：")
    chEntry=tk.Entry(master=enterWordRoot,width=30)
    tipText1.pack()
    enEntry.pack()
    tipText2.pack()
    chEntry.pack()
    enterButton=tk.Button(master=enterWordRoot,text="点我录入单词",command=enterWordFunc)
    enterButton.pack()
nowWordList=[]
nowWordCh=""
nowWordEn=""
def startPractice():
    global allWords,nowWordList, nowWordCh, nowWordEn
    if allWords == []:
        messagebox.showwarning("警告：","你还没有录入生词或者你已经联系完所有生词")
    def checkAns():
        global nowWordList, nowWordCh, nowWordEn,allWords
        userResult=userEntry.get()
        if userResult.lower() == nowWordEn.lower():
            messagebox.showinfo("回答正确！","回答正确！")
            if messagebox.askyesno("删除单词", "您想要删除这个单词吗？"):
                allWords.remove(nowWordList)
                saveDataToFile(allWords)
                messagebox.showinfo("已删除", "单词已从列表中删除。")
        else:
            messagebox.showerror("回答错误！",f"正确答案:{nowWordEn}")
        
        init()
        tipChLabel.config(text=f"中文提示：{nowWordCh}")
        
    practiceRoot=tk.Tk()
    practiceRoot.title("开始练习！")
    def init():
        global nowWordList, nowWordCh, nowWordEn,allWords
        nowWordList=random.choice(allWords)
        nowWordCh=nowWordList[0]
        nowWordEn=nowWordList[1]
    init()
    tipChLabel=tk.Label(master=practiceRoot,text=f"中文提示：{nowWordCh}",font=("Bookman",30, "bold"))
    tipChLabel.pack(pady=(10,10))
    tipEntry=tk.Label(master=practiceRoot,text="请在此处输入你的回答：",font=("Bookman",15, "bold"))
    userEntry=tk.Entry(master=practiceRoot,width=20)
    tipEntry.pack(pady=(10,0))
    userEntry.pack(pady=(0,10))
    checkButton=tk.Button(master=practiceRoot,text="点我检查答案！",command=checkAns,font=("Bookman",15, "bold"))
    checkButton.pack(pady=(10,10))
    practiceRoot.mainloop()
if __name__=="__main__":
    startMenu=tk.Tk()
    startMenu.title("主菜单")
    startMenuLabel=tk.Label(master=startMenu,text="主菜单",font=("Bookman",50, "bold"))
    startMenuLabel.pack(pady=(10,10))
    allWords=loadDataFromFile()
    if allWords==[]:
        tipText=tk.Label(master=startMenu,text="第一次进入！请先录入生词",font=("Bookman",20, "bold"))
    else:
        tipText=tk.Label(master=startMenu,text="欢迎回来！今天要开始练习吗？",font=("Bookman",20, "bold"))
    tipText.pack(pady=(10,10))
    enterWordButton=tk.Button(master=startMenu,text="点我录入生词！",font=("Bookman",15, "bold"),command=enterWord)
    enterWordButton.pack(pady=(10,10))
    startPracticeButton=tk.Button(master=startMenu,text="点我开始练习！",font=("Bookman",15, "bold"),command=startPractice)
    startPracticeButton.pack(pady=(10,10))
    
    startMenu.mainloop()
