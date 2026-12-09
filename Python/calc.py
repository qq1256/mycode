"""第8章小作业：在课堂计算器基础上增加平方、取余和清空功能。"""  # 模块说明

# 必做要求：
# 1. 保留加、减、乘、除四个按钮。
# 2. 增加"平方"按钮，计算第一个数的平方。
# 3. 增加"取余"按钮，计算第一个数除以第二个数的余数，第二个数为0时提示错误。
# 4. 增加"清空"按钮，清空两个输入框和结果框，并把光标送回第一个输入框。
# 提交要求：变量名使用小写，新增代码逐行写中文注释。

import tkinter as tk  # 导入 Tkinter，并用 tk 作为模块的短名称


def activate_window(root, focus_widget):  # 把窗口放到前台，并把光标送进输入框
    root.update_idletasks()  # 先让窗口完成布局，保证窗口已经有实际大小
    root.lift()  # 把计算器窗口抬到其他窗口前面
    root.attributes("-topmost", True)  # 短暂置顶，避免窗口被 PyCharm 挡住
    root.after(300, lambda: root.attributes("-topmost", False))  # 300毫秒后取消置顶
    root.after(100, focus_widget.focus_force)  # 把键盘焦点强制送到第一个输入框


def calculate_values(first_value, second_value, operator):  # 定义与界面分离的计算函数
    if not first_value.strip() or not second_value.strip():  # 检查两个输入框是否为空
        raise ValueError("请输入两个数字")  # 输入为空时给出明确提示
    first_number = float(first_value)  # 把第一个输入字符串转换成浮点数
    second_number = float(second_value)  # 把第二个输入字符串转换成浮点数
    if operator == "+":  # 判断是否执行加法
        result = first_number + second_number  # 计算两个数之和
    elif operator == "-":  # 判断是否执行减法
        result = first_number - second_number  # 计算两个数之差
    elif operator == "*":  # 判断是否执行乘法
        result = first_number * second_number  # 计算两个数之积
    elif operator == "/":  # 判断是否执行除法
        if second_number == 0:  # 检查除数是否为零
            raise ZeroDivisionError("除数不能为 0")  # 用明确错误阻止除以零
        result = first_number / second_number  # 计算两个数之商
    # TODO 1：增加取余分支，判断 operator == "%"，在下面补全取余计算
    elif operator == "%":
        if second_number == 0:
            raise ZeroDivisionError("除数不能为 0")
        result = first_number % second_number
    # TODO 2：增加平方分支，判断 operator == "square"，平方只需要第一个数
    elif operator == "square":
        result = first_number ** 2
    else:  # 处理未知运算符
        raise ValueError("不支持的运算符")  # 用明确错误提示非法运算
    if result.is_integer():  # 判断结果是否正好是整数
        result_text = str(int(result))  # 去掉整数结果末尾多余的小数部分
    else:  # 处理带小数部分的结果
        result_text = f"{result:g}"  # 用紧凑格式显示浮点数
    return result_text  # 返回适合写入界面的结果字符串


def create_calculator():  # 创建计算器窗口和全部控件
    root = tk.Tk()  # 创建主窗口对象
    root.title("简单计算器（请在窗口内输入）")  # 设置窗口标题，提醒输入位置
    root.geometry("860x260")  # 设置足够的宽度，保证两个输入框和四个按钮都显示
    root.resizable(False, False)  # 固定窗口大小，避免控件位置错乱

    first_var = tk.StringVar(master=root, value="")  # 保存第一个操作数的字符串变量
    second_var = tk.StringVar(master=root, value="")  # 保存第二个操作数的字符串变量
    result_var = tk.StringVar(master=root, value="0")  # 保存计算结果的字符串变量

    tk.Label(root, text="第一个数").grid(row=0, column=0, padx=8, pady=12)  # 创建第一个输入框的标签
    first_entry = tk.Entry(root, textvariable=first_var, width=18)  # 创建第一个操作数输入框
    first_entry.grid(row=0, column=1, padx=8, pady=12)  # 把第一个输入框放到第一行

    tk.Label(root, text="第二个数").grid(row=0, column=2, padx=8, pady=12)  # 创建第二个输入框的标签
    second_entry = tk.Entry(root, textvariable=second_var, width=18)  # 创建第二个操作数输入框
    second_entry.grid(row=0, column=3, padx=8, pady=12)  # 把第二个输入框放到第一行

    def calculate(operator):  # 定义按钮事件使用的计算入口
        try:  # 尝试读取数据并完成计算
            result_text = calculate_values(first_var.get(), second_var.get(), operator)  # 计算结果并保存为字符串
            result_var.set(result_text)  # 把结果写回界面上的结果框
            print(f"计算: {first_var.get()} {operator} {second_var.get()} = {result_text}")  # 同时在运行窗口打印
        except ValueError as error:  # 捕获空输入和非数字输入错误
            result_var.set(str(error) if str(error) else "请输入数字")  # 把输入错误显示在结果位置
        except ZeroDivisionError as error:  # 捕获除数为零的错误
            result_var.set(str(error))  # 把除法错误显示在结果位置
        except Exception as error:  # 捕获其他未预期的计算错误
            result_var.set(f"计算出错: {error}")  # 把异常信息直接显示在结果框里

    # TODO 3：定义 clear_inputs()，清空两个输入框和结果框，函数中把两个变量设为空字符串
    def clear_inputs():
        first_var.set("")
        second_var.set("")
        result_var.set("0") # 并把光标送回第一个输入框?不懂
    
    buttons = [  # 定义按钮文字与对应运算符
        ("加", "+", 1, 0),  # 第一行放置加法按钮
        ("减", "-", 1, 1),  # 第一行放置减法按钮
        ("乘", "*", 1, 2),  # 第一行放置乘法按钮
        ("除", "/", 1, 3),  # 第一行放置除法按钮
        ("平方", "square", 1, 4),
        ("取余", "%", 1, 5),
    ]  # 结束按钮定义
    # TODO 4：在 buttons 中增加"平方"和"取余"按钮，参考上面的按钮元组格式
    
    for button_text, operator, row_index, column_index in buttons:  # 依次创建四个运算按钮
        button = tk.Button(root, text=button_text, width=10, command=lambda selected_operator=operator: calculate(selected_operator))
        button.grid(row=row_index, column=column_index, padx=8, pady=8)  # 按行列位置放置运算按钮

    tk.Label(root, text="结果").grid(row=2, column=0, padx=8, pady=12)  # 创建结果标签
    result_entry = tk.Entry(root, textvariable=result_var, width=50, state="readonly")  # 创建只读结果框
    result_entry.grid(row=2, column=1, columnspan=2, padx=8, pady=12, sticky="ew")  # 让结果框跨两列

    exit_button = tk.Button(root, text="退出", width=10, command=root.destroy)  # 创建退出按钮并绑定退出命令
    exit_button.grid(row=2, column=3, padx=8, pady=12)  # 把退出按钮放到结果行右侧

    # TODO 5：增加"清空"按钮，并把 command 绑定到 clear_inputs，按钮可以放在第二行
    clear_button = tk.Button(root, text="清空", width=10, command=clear_inputs)
    clear_button.grid(row=2, column=4, padx=8, pady=12)

    # tk.Label(root, text="作业").grid(row=3, column=0, columnspan=5, pady=5)
    root.bind("<Return>", lambda event: calculate("+"))  # 在窗口其他位置按回车也执行加法
    root.bind("<KP_Enter>", lambda event: calculate("+"))  # 支持数字小键盘的回车键
    activate_window(root, first_entry)  # 把窗口放到前台并聚焦第一个输入框
    return root  # 返回已经创建好的窗口对象


def main():  # 定义图形计算器主函数
    print("正在打开计算器窗口，请在弹出的窗口内输入数字。")  # 在运行窗口提示用户不要在这里输入
    root = create_calculator()  # 创建计算器窗口
    root.mainloop()  # 启动 Tkinter 消息循环并等待用户操作


if __name__ == "__main__":  # 只有直接运行本文件时才打开窗口
    main()  # 启动图形计算器