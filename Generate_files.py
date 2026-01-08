import os
import random
import string
import pyzipper

# 参数设置
total_zips = 20
output_dir = "download"

#获取flag
with open("./flag","rb") as f:
    flag=f.read()

# 创建输出目录
os.makedirs(output_dir, exist_ok=True)

# 用于生成随机可显示字符
def random_visible_string(length):
    return ''.join(random.choices(string.printable.strip(), k=length))

# 用于生成随机的5字符文件名
def random_filename():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=5)) + ".txt"

# 保存压缩包密码（可选）
zip_passwords = {}

# 随机选一个压缩包用于放置flag
flag_zip_index = random.randint(0, total_zips - 1)

for i in range(total_zips):
    zip_name = f"{i:03}.zip"
    zip_path = os.path.join(output_dir, zip_name)

    # 随机三位密码
    password = f"{random.randint(0, 999):03}"
    zip_passwords[zip_name] = password.encode()

    # 随机生成文件名和内容
    filename = random_filename()

    if i == flag_zip_index:
        content = flag
    else:
        content = random_visible_string(random.randint(1, 14))  # 小于15

    # 创建压缩包
    with pyzipper.AESZipFile(zip_path,
                             'w',
                             compression=pyzipper.ZIP_LZMA,
                             encryption=pyzipper.WZ_AES) as zf:
        zf.setpassword(zip_passwords[zip_name])
        zf.writestr(filename, content)
    with open(zip_path, "ab") as f:
        f.write(b'\\d{3}')
    print(f"[*] 创建完成 {zip_name}")
# 输出 flag 信息提示
print(f"[+] Flag 写入在: {flag_zip_index:03}.zip")
print(f"[+] 对应密码为: {zip_passwords[f'{flag_zip_index:03}.zip'].decode()}")
