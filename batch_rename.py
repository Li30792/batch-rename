import re  # 导入标准库 re，用来匹配文件名格式
from pathlib import Path  # 导入标准库 Path，用来处理文件路径

PATTERN = re.compile(r"^IMG_(\d{4})(\d{2})(\d{2})\.jpg(?:\.jpg|\.png)?$")  # 支持 .jpg、.jpg.jpg、.jpg.png 三种结尾

def main():  # 主函数，集中放置整个流程
    raw_path = input("请输入文件夹路径：")  # 读取用户输入的文件夹路径
    if not raw_path.strip():  # 如果用户只输入了空白
        print("路径不能为空。")  # 提示路径无效
        return  # 结束程序，避免误处理当前目录
    folder = Path(raw_path.strip().strip('"'))  # 去掉空白和双引号并转成路径
    if not folder.is_dir():  # 检查路径是否存在并且是文件夹
        print("文件夹不存在或不是文件夹。")  # 提示路径错误
        return  # 结束程序，不做改名
    plans = []  # 保存所有“旧路径和新路径”的对应关系
    for old in sorted(folder.iterdir()):  # 按文件名排序遍历文件夹第一层
        if not old.is_file():  # 只处理普通文件，具体格式交给下一行正则精确判断
            continue  # 跳过文件夹等非普通文件
        match = PATTERN.match(old.name)  # 检查文件名是否符合目标格式
        if not match:  # 如果文件名不符合规则
            continue  # 跳过这个文件
        year, month, day = match.groups()  # 取出正则里的年、月、日
        new_name = f"{year}-{month}-{day}.jpg"  # 拼出新文件名
        plans.append((old, old.with_name(new_name)))  # 保存旧路径和新路径
    if not plans:  # 如果没有找到符合规则的文件
        print("没有找到需要改名的文件。")  # 提示没有可改文件
        return  # 结束程序
    print("即将改名：")  # 打印清单标题
    for old, new in plans:  # 遍历所有待改名项
        print(f"{old.name} -> {new.name}")  # 打印“旧名 -> 新名”
    answer = input("确认执行吗？输入 y 继续，其他输入退出：")  # 询问用户是否确认
    if answer.strip().lower() != "y":  # 只有输入 y 才继续
        print("已取消，没有修改任何文件。")  # 提示用户已取消
        return  # 结束程序，不做任何改名
    for old, new in plans:  # 开始逐个执行清单里的改名
        try:  # 捕获改名时可能出现的系统错误
            if new.exists():  # 如果新文件名已被占用
                print(f"跳过：{old.name}（目标已存在：{new.name}）")  # 打印跳过原因
                continue  # 跳过这一项，继续处理下一项
            old.rename(new)  # 执行真正的改名操作
            print(f"已改名：{old.name} -> {new.name}")  # 打印成功信息
        except OSError as exc:  # 捕获权限不足等原因造成的失败
            print(f"跳过：{old.name}（{exc}）")  # 打印失败原因并继续下一项

if __name__ == "__main__":  # 只有直接运行这个文件时才执行
    main()  # 启动主函数