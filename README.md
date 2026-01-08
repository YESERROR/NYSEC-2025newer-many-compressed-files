# 好多压缩包
## 题目说明
`Generate_files.py`文件用于生成随机1000个压缩包文件，并将flag
随机分布到download下

flask应用用于提供下载压缩包的平台

## WriteUp
先下载一个压缩包，发现要密码，由于有很多压缩包，
拖进010查看线索

![img.png](./.png/img.png)

观察到结尾有正则表达式`\d{3}`，表示匹配3为数字
，联想到压缩包有密码，因此推断所有压缩包都是3为密码

用python脚本批量下载文件，并爆破查找flag头

```python
import pyzipper
import os
import requests

def crack_zip(zip_path):
    for i in range(1000):
        password = f"{i:03d}"
        try:
            with pyzipper.AESZipFile(zip_path) as zf:
                zf.pwd = password.encode()

                # 检查是否能读取文件列表（验证密码）
                file_list = zf.namelist()
                zf.read(file_list[0])  # 尝试读第一个文件内容作为验证

                print(f"[+] 成功解压 {zip_path}，密码是：{password}")

                # 解压所有文件到当前目录
                zf.extractall()

                # 输出所有 .txt 文件内容
                for name in file_list:
                    if name.endswith('.txt'):
                        content = zf.read(name).decode(errors='ignore')
                        if content in 'NYSEC{':
                            print(f"\n==== 找到文件: {name} ====")
                            print(content)
                            exit()
                        else:
                            print(f"\n==== 未找到文件: {name} ====")
                            print(content)
                return True
        except Exception:
            continue
    print(f"[-] 未能爆破 {zip_path}")
    return False

def download_zip():
    # 假设下载地址的格式是 http://example.com/zips/000.zip 到 http://example.com/zips/999.zip
    BASE_URL = "http://0.0.0.0:58745/download/"
    SAVE_DIR = os.getcwd()
    os.makedirs(SAVE_DIR, exist_ok=True)

    for i in range(1000):
        filename = f"{i:03}.zip"
        url = BASE_URL + filename
        save_path = os.path.join(SAVE_DIR, filename)

        try:
            print(f"Downloading: {url}")
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                with open(save_path, "wb") as f:
                    f.write(response.content)
                    print(f"Saved to: {save_path}")
            else:
                print(f"Failed to download {url} - Status code: {response.status_code}")
        except requests.RequestException as e:
            print(f"Error downloading {url}: {e}")

def main():
    for i in range(1000):
        zip_name = f"{i:03d}.zip"
        if os.path.isfile(zip_name):
            crack_zip(zip_name)
        else:
            print(f"[!] 文件不存在：{zip_name}")


if __name__     == "__main__":
    download_zip()
    main()
```

![](./.png/img_1.png)