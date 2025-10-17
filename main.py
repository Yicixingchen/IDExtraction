import zipfile
import os
from pathlib import Path
import rarfile

PATH = 'D:\code\IDExtraction\source'

# 设置 unrar 工具路径（Windows 示例）
rarfile.UNRAR_TOOL = r"D:\app\WinRAR\UnRAR.exe"

def unrar_file(folder_path, extract_to=None):
    """
    解压指定文件夹中的所有RAR文件到目标目录

    Args:
        folder_path (str/Path): 包含RAR文件的源文件夹路径
        extract_to (str/Path, optional): 解压目标目录，默认为源文件夹内创建与RAR同名的子文件夹
    """
    # 转换为Path对象确保路径处理一致性
    folder_path = Path(folder_path)
    if extract_to is not None:
        extract_to = Path(extract_to)

    # 确保源文件夹存在
    if not folder_path.exists():
        raise FileNotFoundError(f"源文件夹不存在: {folder_path}")

    # 遍历文件夹中的文件
    for file_path in folder_path.glob('*'):
        # 只处理.rar文件
        if file_path.suffix.lower() != '.rar':
            continue

        try:
            # 设置解压目录
            target_dir = extract_to if extract_to is not None else folder_path / file_path.stem

            # 创建目标目录
            target_dir.mkdir(parents=True, exist_ok=True)

            # 解压文件
            # with rarfile.RarFile(file_path, 'r') as rar_ref:
            with rarfile.RarFile('D:/code/IDExtraction/source/9.19.rar', 'r') as rar_ref:
                rar_ref.extractall(target_dir)

            print(f"✓ 解压完成: {file_path.name} -> {target_dir}")

        except rarfile.BadRarFile:
            print(f"✗ 文件损坏或不是有效的RAR文件: {file_path.name}")
        except rarfile.PasswordRequired:
            print(f"✗ 需要密码: {file_path.name}")
        except rarfile.RarWrongPassword:
            print(f"✗ 密码错误: {file_path.name}")
        except Exception as e:
            print(f"✗ 解压失败 {file_path.name}: {str(e)}")

unrar_file(PATH)

def unzip_file(zip_path, extract_to):
    """
    解压ZIP文件到指定目录

    :param zip_path: ZIP文件路径
    :param extract_to: 解压目标目录
    """
    if not os.path.exists(extract_to):
        os.makedirs(extract_to)

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_to)
    print(f"解压完成: {zip_path} -> {extract_to}")

def find_excel_files(folder_path):
    """
    从指定文件夹中查找所有Excel文件
    """
    excel_files = []

    # 支持的Excel文件扩展名
    excel_extensions = ['.xlsx', '.xls', '.xlsm', '.xlsb']

    # 遍历文件夹
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        # 检查是否是文件且是Excel文件
        if os.path.isfile(file_path):
            file_ext = os.path.splitext(filename)[1].lower()
            if file_ext in excel_extensions:
                excel_files.append(file_path)
        else:
            file_ext = os.path.splitext(filename)[1].lower()
            zip_ext = ['.zip', '.rar', '.7z']
            # if file_ext not in zip_ext:


    return excel_files


# # 使用示例
# folder_path = r"F:\涉外人员排查\20250924"  # 替换为你的文件夹路径
#
# excel_files = find_excel_files(folder_path)
#
# print(f"找到 {len(excel_files)} 个Excel文件：")
# for file in excel_files:
#     print(file)