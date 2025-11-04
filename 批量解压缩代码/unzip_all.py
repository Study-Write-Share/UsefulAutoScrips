import os
import zipfile
import py7zr
from pathlib import Path

def extract_zip_with_encoding(archive_path, extract_to):
    """
    解压ZIP文件，自动处理中文编码问题
    Windows环境下创建的ZIP文件通常使用GBK编码
    """
    try:
        with zipfile.ZipFile(archive_path, 'r') as zip_ref:
            # 获取所有文件名
            for file_info in zip_ref.infolist():
                # 获取原始字节形式的文件名
                try:
                    # 尝试用UTF-8解码（标准ZIP）
                    filename = file_info.filename
                    # 检查flag_bits，判断是否使用UTF-8编码
                    if file_info.flag_bits & 0x800:
                        # 已经是UTF-8编码，直接使用
                        decoded_name = filename
                    else:
                        # 不是UTF-8，尝试GBK解码（中文Windows常用）
                        try:
                            # 先用CP437编码回字节，再用GBK解码
                            decoded_name = filename.encode('cp437').decode('gbk')
                        except:
                            try:
                                # 如果失败，尝试直接用GBK解码
                                decoded_name = filename.encode('latin1').decode('gbk')
                            except:
                                # 都失败就用原始名称
                                decoded_name = filename
                    
                    # 读取文件内容
                    data = zip_ref.read(file_info.filename)
                    
                    # 构建目标路径
                    target_path = extract_to / decoded_name
                    
                    # 创建必要的目录
                    if decoded_name.endswith('/') or decoded_name.endswith('\\'):
                        # 这是一个目录
                        target_path.mkdir(parents=True, exist_ok=True)
                    else:
                        # 这是一个文件
                        target_path.parent.mkdir(parents=True, exist_ok=True)
                        with open(target_path, 'wb') as f:
                            f.write(data)
                            
                except Exception as e:
                    # 如果单个文件处理失败，记录但继续处理其他文件
                    print(f"    警告: 文件 {file_info.filename} 处理失败: {str(e)}")
                    continue
            
            return True
            
    except Exception as e:
        print(f"    错误: {str(e)}")
        return False

def extract_archive(archive_path, extract_to):
    """
    解压压缩文件到指定目录
    支持 .zip, .7z 格式（不支持.rar）
    """
    archive_path = Path(archive_path)
    extract_to = Path(extract_to)
    
    # 创建目标文件夹
    extract_to.mkdir(parents=True, exist_ok=True)
    
    try:
        if archive_path.suffix.lower() == '.zip':
            print(f"正在解压 ZIP 文件: {archive_path.name}")
            if extract_zip_with_encoding(archive_path, extract_to):
                print(f"  ✓ 解压完成: {archive_path.name}")
                return True
            else:
                raise Exception("解压失败")
            
        elif archive_path.suffix.lower() == '.7z':
            print(f"正在解压 7Z 文件: {archive_path.name}")
            with py7zr.SevenZipFile(archive_path, mode='r') as z:
                z.extractall(path=extract_to)
            print(f"  ✓ 解压完成: {archive_path.name}")
            return True
            
        else:
            print(f"  ○ 跳过不支持的格式: {archive_path.name} (仅支持 .zip 和 .7z)")
            return False
            
    except Exception as e:
        print(f"  ✗ 解压失败: {archive_path.name}")
        print(f"    错误信息: {str(e)}")
        return False

def process_directory(directory_path):
    """
    处理指定目录下的所有压缩包
    """
    directory_path = Path(directory_path)
    
    if not directory_path.exists():
        print(f"目录不存在: {directory_path}")
        return
    
    print(f"\n处理目录: {directory_path}")
    print("=" * 60)
    
    # 支持的压缩文件扩展名（仅支持 .zip 和 .7z，不支持 .rar）
    archive_extensions = {'.zip', '.7z'}
    
    # 查找所有压缩文件
    archive_files = []
    for file in directory_path.iterdir():
        if file.is_file() and file.suffix.lower() in archive_extensions:
            archive_files.append(file)
    
    if not archive_files:
        print("没有找到压缩文件")
        return
    
    print(f"找到 {len(archive_files)} 个压缩文件\n")
    
    # 解压每个压缩文件
    success_count = 0
    for archive_file in archive_files:
        # 获取不带扩展名的文件名作为文件夹名
        folder_name = archive_file.stem
        extract_path = directory_path / folder_name
        
        if extract_archive(archive_file, extract_path):
            success_count += 1
    
    print(f"\n总计: {len(archive_files)} 个文件, 成功: {success_count} 个, 失败: {len(archive_files) - success_count} 个")

def main():
    # 工作目录
    base_path = Path(r"C:\Users\13080\Desktop\打分\微机原理")
    
    # 两个需要处理的目录
    dir1 = base_path / "201微机原理" / "201微机原理"
    dir2 = base_path / "202" / "微机原理实验报告202" / "微机原理实验报告"
    
    print("=" * 60)
    print("压缩包批量解压工具")
    print("=" * 60)
    
    # 处理第一个目录
    process_directory(dir1)
    
    # 处理第二个目录
    process_directory(dir2)
    
    print("\n" + "=" * 60)
    print("所有任务完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()

