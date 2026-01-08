from flask import Flask,send_from_directory, render_template
import os
app = Flask(__name__)

# 设置下载目录（绝对路径更安全）
DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "download")
@app.route('/')
def index():  # put application's code here
    return render_template('index.html')

@app.route('/download')
def download():
    # 列出 /download 目录下的文件
    files = []
    for filename in os.listdir(DOWNLOAD_DIR):
        path = os.path.join(DOWNLOAD_DIR, filename)
        if os.path.isfile(path):  # 只显示文件，忽略子目录
            files.append(filename)
    return render_template("download.html", files=files)

def is_safe_path(directory, filename):
    """检查文件名是否安全"""
    # 禁止相对路径和特殊字符
    if ".." in filename or filename.startswith("/"):
        return False
    # 规范化路径后检查是否仍在目标目录
    full_path = os.path.normpath(os.path.join(directory, filename))
    return full_path.startswith(directory)

@app.route("/download/<filename>")
def download_file(filename):
    # 安全检查：防止路径穿越攻击
    if not is_safe_path(DOWNLOAD_DIR, filename):
        abort(404)
    if not os.path.isfile(os.path.join(DOWNLOAD_DIR, filename)):
        abort(404)
    return send_from_directory(DOWNLOAD_DIR, filename, as_attachment=True)

if __name__ == '__main__':
    app.run()
