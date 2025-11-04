"""
Word文档批量转换为PDF
支持.doc和.docx格式
使用Windows COM接口调用Word，更加稳定可靠
"""
import os
import sys
from pathlib import Path
import win32com.client
import pythoncom

def convert_word_to_pdf(folder_path=None):
    """
    将指定文件夹中的所有Word文档转换为PDF格式
    
    Args:
        folder_path: 文件夹路径，默认为当前目录
    """
    # 如果没有指定路径，使用当前目录
    if folder_path is None:
        folder_path = os.getcwd()
    
    folder_path = Path(folder_path)
    
    # 查找所有的.doc和.docx文件
    word_files = list(folder_path.glob('*.doc')) + list(folder_path.glob('*.docx'))
    
    if not word_files:
        print("未找到任何Word文档！")
        return
    
    print(f"找到 {len(word_files)} 个Word文档")
    print("-" * 50)
    
    # 初始化COM
    pythoncom.CoInitialize()
    
    # 创建Word应用对象
    try:
        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False  # 不显示Word窗口
        word.DisplayAlerts = 0  # 不显示警告
    except Exception as e:
        print(f"错误：无法启动Microsoft Word")
        print(f"请确保已安装Microsoft Word")
        print(f"详细错误：{str(e)}")
        pythoncom.CoUninitialize()
        return
    
    success_count = 0
    fail_count = 0
    
    # wdFormatPDF = 17 (Word中PDF格式的常量)
    wdFormatPDF = 17
    
    for word_file in word_files:
        doc = None
        try:
            # 生成PDF文件名（保持原文件名，只改扩展名）
            pdf_file = word_file.with_suffix('.pdf')
            
            # 转换为绝对路径
            word_path = str(word_file.absolute())
            pdf_path = str(pdf_file.absolute())
            
            print(f"正在转换: {word_file.name}")
            
            # 打开Word文档
            doc = word.Documents.Open(word_path, ReadOnly=True)
            
            # 保存为PDF
            doc.SaveAs(pdf_path, FileFormat=wdFormatPDF)
            
            # 关闭文档
            doc.Close(False)
            doc = None
            
            print(f"✓ 转换成功: {pdf_file.name}")
            success_count += 1
            
        except Exception as e:
            print(f"✗ 转换失败: {word_file.name}")
            print(f"  错误信息: {str(e)}")
            fail_count += 1
            
            # 确保文档被关闭
            if doc is not None:
                try:
                    doc.Close(False)
                except:
                    pass
        
        print("-" * 50)
    
    # 退出Word应用
    try:
        word.Quit()
    except:
        pass
    
    # 清理COM
    pythoncom.CoUninitialize()
    
    # 打印总结
    print(f"\n转换完成！")
    print(f"成功: {success_count} 个")
    print(f"失败: {fail_count} 个")
    print(f"总计: {len(word_files)} 个")

if __name__ == "__main__":
    print("=" * 50)
    print("Word文档批量转换为PDF")
    print("=" * 50)
    
    # 转换当前目录下的所有Word文档
    convert_word_to_pdf()

