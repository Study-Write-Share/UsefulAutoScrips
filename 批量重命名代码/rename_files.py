import os
import sys
from pathlib import Path

def rename_files_in_folder(folder_path, suffix="（已阅）"):
    """
    重命名指定文件夹中的所有文件，在文件名后添加指定后缀
    
    Args:
        folder_path: 文件夹路径
        suffix: 要添加的后缀，默认为"（已阅）"
    """
    # 确保文件夹存在
    if not os.path.exists(folder_path):
        print(f"警告：文件夹不存在 - {folder_path}")
        return
    
    # 统计信息
    renamed_count = 0
    skipped_count = 0
    
    print(f"\n处理文件夹：{folder_path}")
    print("-" * 80)
    
    # 遍历文件夹中的所有项目
    try:
        for item in os.listdir(folder_path):
            item_path = os.path.join(folder_path, item)
            
            # 只处理文件，跳过文件夹
            if os.path.isfile(item_path):
                # 检查文件名是否已经包含后缀
                if suffix in item:
                    print(f"跳过（已包含标记）：{item}")
                    skipped_count += 1
                    continue
                
                # 分离文件名和扩展名
                file_name, file_ext = os.path.splitext(item)
                
                # 构建新文件名
                new_name = f"{file_name}{suffix}{file_ext}"
                new_path = os.path.join(folder_path, new_name)
                
                # 重命名文件
                try:
                    os.rename(item_path, new_path)
                    print(f"已重命名：{item} -> {new_name}")
                    renamed_count += 1
                except Exception as e:
                    print(f"重命名失败：{item} - 错误：{str(e)}")
            else:
                print(f"跳过（文件夹）：{item}")
    
    except Exception as e:
        print(f"处理文件夹时出错：{str(e)}")
    
    print("-" * 80)
    print(f"完成！共重命名 {renamed_count} 个文件，跳过 {skipped_count} 个文件\n")
    
    return renamed_count, skipped_count


def main():
    """主函数"""
    print("=" * 80)
    print("文件批量重命名工具 - 添加（已阅）标记")
    print("=" * 80)
    
    # 定义要处理的文件夹路径
    folders = [
        r"201微机原理\201微机原理",
        r"202\微机原理实验报告202\微机原理实验报告"
    ]
    
    total_renamed = 0
    total_skipped = 0
    
    # 处理每个文件夹
    for folder in folders:
        renamed, skipped = rename_files_in_folder(folder)
        total_renamed += renamed
        total_skipped += skipped
    
    # 总结
    print("=" * 80)
    print(f"所有文件夹处理完成！")
    print(f"总计：重命名 {total_renamed} 个文件，跳过 {total_skipped} 个文件")
    print("=" * 80)


if __name__ == "__main__":
    # 确认操作
    print("此程序将在以下文件夹中的所有文件名后添加'（已阅）'标记：")
    print("1. 201微机原理\\201微机原理")
    print("2. 202\\微机原理实验报告202\\微机原理实验报告")
    print()
    
    # 检查是否有命令行参数 --yes 来跳过确认
    if len(sys.argv) > 1 and sys.argv[1] == '--yes':
        main()
    else:
        try:
            user_input = input("是否继续？(y/n): ")
            if user_input.lower() in ['y', 'yes', '是']:
                main()
            else:
                print("操作已取消。")
        except EOFError:
            print("\n检测到非交互式环境，请使用 'python rename_files.py --yes' 来运行")
            sys.exit(1)

