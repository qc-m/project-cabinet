def main():
    import os
    import win32api
    import win32con
    import signal
    import psutil
    import time
    from pynput import mouse
    import ctypes
    from ctypes import wintypes
    from colored import fg,stylize

    ntdll = ctypes.WinDLL('ntdll')
    ntdll.NtSuspendProcess.argtypes = [wintypes.HANDLE]
    ntdll.NtResumeProcess.argtypes = [wintypes.HANDLE]
    def printInf(text):
        print(stylize(text,fg("green")))
    def printErr(text):
        print(stylize(text,fg("red")))
    def printSuc(text):
        print(stylize(text,fg("blue")))
    process_name = "StudentMain.exe" 
    def closeJy():
        for proc in psutil.process_iter(['pid', 'name']):
            if proc.info['name'] == process_name:
                pid = proc.info['pid']
                try:
                    handle = ctypes.windll.kernel32.OpenProcess(0x1F0FFF, False, pid)
                    ntdll.NtSuspendProcess(handle)
                    printSuc(f"挂起成功！！pid:{pid}")

                    ctypes.windll.kernel32.CloseHandle(handle)
                    return 0
                except Exception as e:
                    printErr(f"挂起失败!!错误：{e}")
                    return -1
        printErr("守护模式：未找到极域！！！")
    def kill_process_by_name(process_name):
        for proc in psutil.process_iter():
            if proc.name().lower() == process_name.lower():
                try:
                    os.kill(proc.pid, signal.SIGKILL)
                except:
                    return -1
        return 1

    state=os.system("taskkill /f /im StudentMain.exe")
    if str(state)=="0":
        printSuc("成功结束极域！！！")
    elif str(state)=="128":
        printErr("未找到极域，你是否已经结束了它？")
    else:
        printErr(f"警告：发生错误，错误码：{state}")
        printInf("即将强制关闭极域")
        state=kill_process_by_name("StudentMain.exe")
        if state==1:
            printSuc("关闭成功！")
        else:
            printErr("结束极域失败！")
    ###进入守护模式###

    def handler(event):
        if event in (win32con.CTRL_SHUTDOWN_EVENT, win32con.CTRL_LOGOFF_EVENT):
            os.system("taskkill /f /im StudentMain.exe")
            kill_process_by_name("StudentMain.exe")
            state=os.system("shutdown /a")
            if str(state)=="0":
                printSuc("检测到系统关机，已经阻止")
            else:
                printErr("无法阻止系统关机！")
    win32api.SetConsoleCtrlHandler(handler, True)


    SCREEN_WIDTH = 1920  # 屏幕宽度
    SCREEN_HEIGHT = 1080  # 屏幕高度
    CORNER_WIDTH = 100  # 右上角区域宽度
    CORNER_HEIGHT = 100  # 右上角区域高度

    start_time_left = None
    start_time_right = None
    def is_in_top_right_corner(x, y):
        return x >= SCREEN_WIDTH - CORNER_WIDTH and y <= CORNER_HEIGHT
    def is_in_top_left_corner(x,y):
        return x <=CORNER_WIDTH and y <= CORNER_HEIGHT

    def on_move(x, y):
        global start_time_left,start_time_right
        if is_in_top_right_corner(x, y):
            if start_time_right is None:  # 如果鼠标刚进入右上角
                start_time_right = time.time()
            elif time.time() - start_time_right >= 6:
                printInf("守护模式：开始尝试结束极域")
                execute_instruction()
                start_time_right = None
        elif is_in_top_left_corner(x,y):
            if start_time_left is None:  # 如果鼠标刚进入左上角
                start_time_left = time.time()
            elif time.time() - start_time_left >= 6:
                printInf("守护模式：开始尝试挂起极域！！")
                closeJy()
                start_time_left = None
        else:
            start_time_left = None
            start_time_right= None
    def execute_instruction():
        state=os.system("taskkill /f /im StudentMain.exe")
        if str(state)=="0":
            printSuc("成功结束极域！！！")
        elif str(state)=="128":
            printErr("未找到极域，你是否已经结束了它？")
        else:
            printErr(f"警告：发生错误，错误码：{state}")
            printInf("即将强制关闭极域")
            state=kill_process_by_name("StudentMain.exe")
            if state==1:
                printSuc("关闭成功！")
            else:
                printErr("结束极域失败！")


    with mouse.Listener(on_move=on_move) as listener:
        printInf("守护模式开始！如果希望结束控屏请将鼠标放在右上角6s，如果希望挂起极域请将鼠标放在左上角6s")
        listener.join()
if __name__ == "__main__":
    main()
