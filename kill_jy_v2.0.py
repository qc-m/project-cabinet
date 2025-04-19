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


    ntdll = ctypes.WinDLL('ntdll')
    ntdll.NtSuspendProcess.argtypes = [wintypes.HANDLE]
    ntdll.NtResumeProcess.argtypes = [wintypes.HANDLE]

    process_name = "StudentMain.exe" 
    def closeJy():
        for proc in psutil.process_iter(['pid', 'name']):
            if proc.info['name'] == process_name:
                pid = proc.info['pid']
                try:
                    handle = ctypes.windll.kernel32.OpenProcess(0x1F0FFF, False, pid)
                    ntdll.NtSuspendProcess(handle)
                    print(f"挂起成功！！pid:{pid}")

                    ctypes.windll.kernel32.CloseHandle(handle)
                except Exception as e:
                    print(f"挂起失败!!错误：{e}")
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
        print("成功结束极域！！！")
    elif str(state)=="128":
        print("未找到极域，你是否已经结束了它？")
    else:
        print(f"警告：发生错误，错误码：{state}")
        print("即将强制关闭极域")
        state=kill_process_by_name("StudentMain.exe")
        if state==1:
            print ("关闭成功！")
        else:
            print("结束极域失败！")
    ###进入守护模式###

    def handler(event):
        if event in (win32con.CTRL_SHUTDOWN_EVENT, win32con.CTRL_LOGOFF_EVENT):
            os.system("taskkill /f /im StudentMain.exe")
            kill_process_by_name("StudentMain.exe")
            state=os.system("shutdown /a")
            if str(state)=="0":
                print("检测到系统关机，已经阻止")
            else:
                print("无法阻止系统关机！")
    win32api.SetConsoleCtrlHandler(handler, True)


    SCREEN_WIDTH = 1920  # 屏幕宽度
    SCREEN_HEIGHT = 1080  # 屏幕高度
    CORNER_WIDTH = 100  # 右上角区域宽度
    CORNER_HEIGHT = 100  # 右上角区域高度

    start_time = None

    def is_in_top_right_corner(x, y):
        return x >= SCREEN_WIDTH - CORNER_WIDTH and y <= CORNER_HEIGHT
    def is_in_top_left_corner(x,y):
        return x <=CORNER_WIDTH and y <= CORNER_HEIGHT

    def on_move(x, y):
        global start_time
        if is_in_top_right_corner(x, y):
            if start_time is None:  # 如果鼠标刚进入右上角
                start_time = time.time()
            elif time.time() - start_time >= 10:
                print("守护模式：开始尝试结束极域")
                execute_instruction()
                start_time = None
        if is_in_top_left_corner(x,y):
            if start_time is None:  # 如果鼠标刚进入右上角
                start_time = time.time()
            elif time.time() - start_time >= 10:
                print("守护模式：开始尝试挂起极域！！")
                closeJy()
                start_time = None
        else:
            start_time = None

    def execute_instruction():
        state=os.system("taskkill /f /im StudentMain.exe")
        if str(state)=="0":
            print("成功结束极域！！！")
        elif str(state)=="128":
            print("未找到极域，你是否已经结束了它？")
        else:
            print(f"警告：发生错误，错误码：{state}")
            print("即将强制关闭极域")
            state=kill_process_by_name("StudentMain.exe")
            if state==1:
                print ("关闭成功！")
            else:
                print("结束极域失败！")


    with mouse.Listener(on_move=on_move) as listener:
        print("守护模式开始！如果希望结束控屏请将鼠标放在右上角10s")
        listener.join()
main()
