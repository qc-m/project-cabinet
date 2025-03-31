print('''开发时间：2024年12月8日12:07:34
版本号：2.9
制作者：马千程，保留对其更新、删除权力，输入help以获取帮助
当前版本免费：是
该版本正在测试中……
3.0前瞻预告：
1,支持读取.elanguage型文件
2,支持if和break''')
f=open("debug.txt","a")
def pretreatment(code_list_init):
    f.write(code_list_init)
    f.write("\n")
            
    if code_list_init=='':#空字符串
       return 0
    #处理注释逻辑，格式：##注释内容
    if "##" in code_list_init:
       code_list_init=code_list_init.split("##")[0]
    #处理多行代码逻辑，格式：代码行1&&代码行2
    # 处理多行代码逻辑，格式：代码行1&&代码行2
    if "&&" in code_list_init:
       code_lines = code_list_init.split("&&")
       for code_line in code_lines:
           act(code_line.strip())  # 使用strip()移除可能存在的空白字符

       return 0
    
    act(code_list_init)
import sys
try:
    import time
    def code_help():
        print('''欢迎来到“易语言”。
    本语言虽然使用英文编程，但是其设计目标是让每个人都学会编程（虽然完全不规范）！
    现阶段，本语言指令比较少，所以也比较简单，请输入您要了解的指令/特殊用法的数字编号：
    1-->MAKE指令
    2-->EXIT指令
    3-->SYSTEM指令
    4-->OUTPUT指令
    5-->MAKE_FILE、READ_FILE、WRITE_TO_FILE和CLEAR_FILE指令
    6-->INPUT指令
    7-->MAKE_LIST指令
    8-->变量赋值为另一个变量
    9-->注释、多行代码
    10-->DELETE指令
    11-->退出帮助''')
        while 1:
            x=int(input())
            
            if x==1:
                print("MAKE语句用于定义变量，格式：MAKE,变量名,变量值。切记参数之间以英文逗号隔开")
            elif x==2:
                print("EXIT语句用于退出程序，格式：EXIT")
            elif x==3:
                print("SYSTEM指令用于执行一些系统代码，格式SYSETM,系统指令（如 start cmd）")
            elif x==4:
                print("OUTPUT指令可以输出变量、文字、数字等，不限个数！格式：OUTPUT,输出内容1,输出内容2……")
            elif x==5:
                print('''
MAKE_FILE：创造一个文件
用法：MAKE_FILE，要创建的文件名
WRITE_TO_FILE:向文件内写入东西
格式：WRITE_TO_FILE，文件名，要写入的内容
CLEAR_FILE：清除文件内所有内容
格式：CLEAR_FILE，文件名

''')
            elif x==6:
                print("INPUT语句用来接收用户输入的内容，并将其存入一个指定的变量中！格式：INPUT,变量名，提示词（可选）")
            elif x==7:
                print("MAKE_LIST指令可以生成一个列表，然后通过->存入一个变量中！格式：MAKE_LIST,1,2,3,4……->变量名")
            elif x==8:
                print("格式:a<-b以将b的值给a，注意：a和b都必须存在，先用MAKE定义a吧！")
            elif x==9:
                print("你可以使用##来将后面的内容全部注释掉！多行代码格式：语句1&&语句2……不限语句个数！")
            elif x==10:
                print("DELETE语句可以删除一个变量！请提供一个要删除的变量名，否则将直接删除全部变量")
            elif x==11:
                print("祝你使用易语言愉快！")
                time.sleep(1)
                return 1

    #初始化功能函数
    
    def loop(code_list):#标准格式：loop,loop_num,loop_code_1,loop_code_2
        global variable_dictionary
        try:#检查是不是整型
            int(code_list[1])
        except:#不是整型
            #接下来检查是不是变量
            if code_list[1] in variable_dictionary.keys():
                #是变量
                code_list[1]=variable_dictionary[code_list[1]]
            elif is_list_index(code_list[1]):#最麻烦的一个地方：是列表索引
                t=code_list[1].split(":")
                code_list[1]=variable_dictionary[t[0]][int(t[1])-1]
            else:#用户在乱搞，不理它
                return -1
                
                
        finally:#是整型,或者用户没瞎搞
            code_list[2].split(";")
            for i in range(int(code_list[1])):
                for j in code_list[2:]:
                    act(j)#面对困难，最好的方法是直接换一种解决思路~
                    
        
    def delete(code_list)->int:
        global variable_dictionary
        if len(code_list)==2:
            del variable_dictionary[code_list[1]]
        elif len(code_list)==1:#清除全部变量
            variable_dictionary={"MAKER":"马千程","VERSION":"v2.9"}
        else:
            print("Error:The DELETE statement requires one parameters, but you provided two or more parameters")
    def push_list(code_list):
        if len(code_list)==3:
            #将一个元素推入列表末尾
            if code_list[1] in variable_dictionary.keys():
                variable_dictionary[code_list[1]].append(code_list[2])
            else:
                print("ERROR:The name is not defined!")
                return 0
        elif len(code_list)==4:
            #push_list,列表名称,加入的元素,列表索引
            if 0:
                print("Error: Index exceeds list limit")
                return 0
            else:
                if code_list[1] not in variable_dictionary.keys():
                    print("ERROR:The name is not defined!")
                    return 0
                else:
                    variable_dictionary[code_list[1]].insert(int(code_list[-1])-1,code_list[2])
                
        else:
            return -1
    def assign_list_element(t):
        global variable_dictionary
        # 将一个列表中的一个元素赋值给另一个列表中的一个元素，格式为 "a:4<-b:3"
        source_list_name, source_index = t[1].split(":")
        target_list_name, target_index = t[0].split(":")
        
        # 由于列表索引从1开始，减去1来适应Python的0起始索引
        source_index = int(source_index) - 1
        target_index = int(target_index) - 1
        
        # 获取源列表中指定索引的值
        source_value = variable_dictionary[source_list_name][source_index]
        
        # 将源值赋给目标列表的指定索引位置
        variable_dictionary[target_list_name][target_index] = source_value
    def is_list_index(string)->bool:
        if ":"not in string:
            return False
        else:
            t=string.split(":")
            if len(t)!=2:
                return False
            else:
                if t[0] in variable_dictionary.keys():
                    
                    try:
                        index=int(t[1])#检查t[1]是整数
                        if type(variable_dictionary[t[0]])==type([1,2]):#检查t[0]是列表
                            if index<=len(variable_dictionary[t[0]]):#检查t[1]在列表索引极限内
                                return True
                            else:
                                return False
                        else:
                            return False
                    except:
                        return False
                    else:
                        return True
    def DEBUG(code_list,open_breakpoint=False):
        exac(code_list[1])
        if open_breakpoint:
            breakpoint()
    def system(code_list):
        import os
        if len(code_list)==2:
            os.system(code_list[1])
        elif len(code_list)<2:
            print("Error:The SYSTEM statement requires two parameters, but you provided one or zero parameter")
        elif len(code_list)>2:
            print("Error:The SYSTEM statement requires two parameters, but you provided two or more parameters")
    def make(code_list):
        global variable_dictionary
        if len(code_list)==3 and code_list[1] not in key_words:
            variable_dictionary[code_list[1]]=code_list[2]
        elif len(code_list)==3 and code_list[1] in key_words:
            print("Error: You cannot use keywords as variable names")
        elif len(code_list)>3 and code_list[1] not in key_words:
            print("Error:The MAKE statement requires two parameters, but you provided three or more parameters")
        elif len(code_list)<2:
            print("Error:The MAKE statement requires two parameters, but you provided one or zero parameter")
    def output(code_list):
        if len(code_list)>1:
            for i in code_list[1:]:
                if i=="endline":
                    print()
                    continue
                if i not in variable_dictionary.keys():
                    print(i,end="")
                else:
                    print(variable_dictionary[i],end="")
              
        else:
            pass#用户只输入了OUTPUT，不做任何事
    def write_to_file(code_list):
            file=open(code_list[1],"a")
            for i in code_list[1:]:
                file.write(i)
            file.close()
            print("File writed successfully")
    def make_file(code_list):
            if len(code_list)==2:#用户正确处理
                temp_file=open(code_list[1],mode="w")
                temp_file.close()
                print("File maked successfully")
            else:
                print("Error:The MAKE_FILE statement requires one parameters, but you provided two or more parameters")
    def clear_file(code_list):
            if len(code_list)==2:
                temp_file=open(code_list[1],mode="w")
                temp_file.close()
                print("File cleared successfully")
            else:
                print("Please enter one parameter: file name to clear all contents of the file")
    def read_file(code_list):
            if len(code_list)==3:#用户正确处理逻辑
                file=open(code_list[1],"r")
                variable_dictionary[code_list[2]]=[]
                for i in file.readlines():
                    variable_dictionary[code_list[2]].append(i)
            else:
                print("Error:The READ_FILE statement requires three parameters, but you provided four or more parameters")
    def Input(code_list):
            global variable_dictionary
            if len(code_list)==3:#用户正确处理逻辑
                t=input(code_list[2])
                try:
                    variable_dictionary[code_list[1]]=float(t)
                except:
                    variable_dictionary[code_list[1]]=t
                else:
                    variable_dictionary[code_list[1]]=float(t)
            elif len(code_list)==2:
                t=input()
                try:
                    variable_dictionary[code_list[1]]=float(t)
                except:
                    variable_dictionary[code_list[1]]=t
                else:
                    variable_dictionary[code_list[1]]=float(t)
                
            else:
                print("Please enter two parameters: variable name and prompt information to obtain user input and store it in the variable")
    def make_list(code_list,code_list_init):
            if len(code_list)>1:#至少有一项元素被添加进列表中
                t=code_list_init.split("->")
                if len(t)==2:
                    if t[1] not in key_words:
                        variable_dictionary[t[1]]=[]
                        for i in t[0].split(",")[1:]:
                            variable_dictionary[t[1]].append(i)
                    else:
                        print("Error: You cannot use keywords as variable names")
                else:
                    return 1#用户没有声明要把元素加入到哪个列表中，无视
            else:
                return 1#用户只输入了一个MAKE_LIST,无视
    def run_file(code_list):#run_file,file_name
        try:
            with open(code_list[1],"r",encoding="utf-8") as run_f:
                for i in run_f.readlines():
                    pretreatment(i)
        except:
            print("Failed to read file, please check if the file name is valid")
        
    # 初始化变量
    variable_dictionary={"MAKER":"马千程","VERSION":"v2.5"}
    key_words=["MAKE","EXIT","SYSETM","OUTPUT","MAKE_FILE","READ_FILE","CLEAR_FILE","WRITE_TO_FILE","INPUT","MAKE_LIST","->","##","&&",""]#变量名不能为NONE或空字符串！
    def act(code_list_init):
        global variable_dictionary
        code_list=code_list_init.split(",")
        action=code_list[0]
        #处理数据
        if action=="help":
            code_help()
        elif action=="EXIT":
            import sys
            sys.exit(0)
        elif action=="MAKE":
            make(code_list)
        elif action=="SYSTEM":
            system(code_list)
        elif action=="OUTPUT":
            output(code_list)
        elif action=="MAKE_FILE":
            make_file(code_list)
        elif action=="WRITE_TO_FILE":#WRITE_TO_FILE,FILE_NAME,WRITE_TEXT,2,3,4……
            write_to_file(code_list)
        elif action=="CLEAR_FILE":
            clear_file(code_list)
        elif action=="READ_FILE":
            read_file(code_list)
        elif action=="INPUT":
            Input(code_list)
        elif action=="MAKE_LIST":
            make_list(code_list,code_list_init)
        elif action=="DELETE":
            delete(code_list)
        elif action=="PUSH_LIST":
            push_list(code_list)
        elif action=="LOOP":
            loop(code_list)
        elif action=="DEBUG":
            debug(code_list,input("DEBUG_ON?")=="y")
        elif action=="RUN_FILE":
            run_file(code_list)
        else:
            if action in list(variable_dictionary.keys()):
                print(variable_dictionary[action])#变量逻辑
                
            elif ":" in code_list_init and "<-"not in code_list_init and "->" not in code_list_init:
                #处理列表下标逻辑,格式name:x
                if 1:
                    t=code_list_init.split(":")
                    index=int(t[1])
                    if len(t)==2:
                        if t[0] in variable_dictionary and type(variable_dictionary[t[0]])==type([0,1]):
                            
                            if index-1<=len(variable_dictionary[t[0]]):
                                try:
                                    print(variable_dictionary[t[0]][index-1])
                                except:
                                    print("Unknown error: Please check if the index is correct")
                                finally:
                                    pass
                            else:
                                print("Error: Index exceeds list limit")
                        else:
                            print("Error: List does not exist")
                    else:
                        print("List index format:' list_name: index'")
                    return 0
                        
            elif "+" in code_list_init:#变量增加
                t=code_list_init.split("+")#标准格式：a+xnum
                if len(t)==2:#检查格式是否为标准格式
                    if t[0] in variable_dictionary:#检查变量是否存在
                        try:    
                            variable_dictionary[t[0]]=float(variable_dictionary[t[0]])
                        except:#不是整型,报错
                            print("Can only calculate the difference between two integers, not lists or other types")
                            return 0
                        else:#是整型
                            try:
                                float(t[1])
                            except:
                                try:
                                    float(variable_dictionary[t[1]])
                                except:
                                    print("TypeError: can only concatenate str (not \"int\") to str")
                                else:
                                    variable_dictionary[t[0]]+=float(variable_dictionary[t[1]])
                            else:
                                variable_dictionary[t[0]]+=float(t[1])
                    else:
                        try:
                            print(eval(code_list_init))
                            return 0
                        except Exception as e:
                            print(e)
                        finally:
                            pass
                else:
                    try:
                        print(eval(code_list_init))
                        return 0
                    except Exception as e:
                        print(e)
                    finally:
                        pass
            elif "-" in code_list_init:#变量减法
                t=code_list_init.split("-")#标准格式：a-xnum
                if len(t)==2:#检查格式是否为标准格式
                    if t[0] in variable_dictionary:#检查变量是否存在
                        try:    
                            variable_dictionary[t[0]]=float(variable_dictionary[t[0]])
                        except:#不是整型,报错
                            print("Can only calculate the difference between two integers, not lists or other types")
                            return 0
                        else:#是整型
                            try:
                                float(t[1])
                            except:
                                try:
                                    float(variable_dictionary[t[1]])
                                except:
                                    print("TypeError: can only concatenate str (not \"int\") to str")
                                else:
                                    variable_dictionary[t[0]]-=float(variable_dictionary[t[1]])
                            else:
                                variable_dictionary[t[0]]-=float(t[1])
                    else:
                        try:
                            print(eval(code_list_init))
                            return 0
                        except Exception as e:
                            print(e)
                        finally:
                            pass
                else:
                    try:
                        print(eval(code_list_init))
                        return 0
                    except Exception as e:
                        print(e)
                    finally:
                        pass
            elif "/" in code_list_init:#变量除法
                t=code_list_init.split("/")#标准格式：a/xnum
                if len(t)==2:#检查格式是否为标准格式
                    if t[0] in variable_dictionary:#检查变量是否存在
                        try:    
                            variable_dictionary[t[0]]=int(variable_dictionary[t[0]])
                        except:#不是整型,报错
                            print("Can only calculate the difference between two integers, not lists or other types")
                            return 0
                        else:#是整型
                            try:
                                float(t[1])
                            except:
                                try:
                                    float(variable_dictionary[t[1]])
                                except:
                                    print("TypeError: can only concatenate str (not \"int\") to str")
                                else:
                                    variable_dictionary[t[0]]/=float(variable_dictionary[t[1]])
                            else:
                                variable_dictionary[t[0]]/=float(t[1])
                    else:
                        try:
                            print(eval(code_list_init))
                            return 0
                        except Exception as e:
                            print(e)
                        finally:
                            pass
            elif "*" in code_list_init:#变量乘法
                t=code_list_init.split("*")#标准格式：a*xnum
                if len(t)==2:#检查格式是否为标准格式
                    if t[0] in variable_dictionary:#检查变量是否存在
                        try:    
                            variable_dictionary[t[0]]=int(variable_dictionary[t[0]])
                        except:#不是整型,报错
                            print("Can only calculate the difference between two integers, not lists or other types")
                            return 0
                        else:#是整型
                            try:
                                float(t[1])
                            except:
                                try:
                                    float(variable_dictionary[t[1]])
                                except:
                                    print("TypeError: can only concatenate str (not \"int\") to str")
                                else:
                                    variable_dictionary[t[0]]*=float(variable_dictionary[t[1]])
                            else:
                                variable_dictionary[t[0]]*=float(t[1])
                    else:
                        try:
                            print(eval(code_list_init))
                            return 0
                        except Exception as e:
                            print(e)
                        finally:
                            pass
                else:
                    try:
                        print(eval(code_list_init))
                        return 0
                    except Exception as e:
                        print(e)
                    finally:
                        pass
            elif "<-" in code_list_init:#变量传递,格式：a<-b,将b的值给a
                t=code_list_init.split("<-")#t存储内容:[a:4,b:3]
                if len(t)==2:
                    if t[0] in variable_dictionary.keys() and t[1] in variable_dictionary.keys() :
                        variable_dictionary [t[0]]=variable_dictionary [t[1]]#变量交换
                        
                    elif is_list_index(t[0]) and is_list_index(t[1]):  # 将一个列表中的一个元素赋值给另一个列表中的一个元素，a:4<-b:3
                        assign_list_element(t)
                        
                    elif is_list_index(t[0]) and not is_list_index(t[1]):#将一个变量赋值给一个列表中的一个元素，a:4<-b
                        t1=t[0].split(":")#t1存储内容：[a,4]
                        if t[1] in variable_dictionary.keys():
                            variable_dictionary[t1[0]][int(t1[1])-1]=variable_dictionary[t[1]]
                        else:
                            variable_dictionary[t1[0]][int(t1[1])-1]=t[1]
                    elif not is_list_index(t[0]) and is_list_index(t[1]):#将一个列表中的一个元素赋值给一个变量，a<-b:3
                        t1=t[1].split(":")
                        variable_dictionary[t[0]]=variable_dictionary[t1[0]][int(t1[1])-1]
                    else:
                        if t[0] in variable_dictionary.keys():
                            variable_dictionary[t[0]]=t[1]
                        
                            
                else:
                    print("Invalid statement")
            else:
                try:
                    print(eval(code_list_init))
                    return 0
                except Exception as e:
                    print(e)
                finally:
                    pass
    while True:
        if __name__=="__main__":
            
            print(">>>",end="")
            
            code_list_init=input()
            pretreatment(code_list_init)

            
        else:
            break
except Exception as e:
    
    f.write(str(variable_dictionary))
    f.write(str("\n"))
    f.write(str(e))   
    print("fatal error!please send debuger.txt to me!I will fix this bug at once!")
    print(e)
except SystemExit:
    # 处理系统退出信号
    sys.exit()
    
