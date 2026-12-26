"""第 12 章小练习：① 复制文件/目录 ② 用文件保存用户信息实现注册与登录。

运行：py examples/ch12_file_io/04_practice.py
说明：所有数据都写在系统临时目录，不会留在仓库里。
"""

import shutil
import tempfile
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


# ---------- 练习 1：复制文件与目录 ----------
def copy_file(src: Path, dst: Path) -> None:
    """复制文件：目标路径需要包含文件名。"""
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)  # copy2 会连同修改时间等元数据一起复制


def copy_tree(src: Path, dst: Path) -> None:
    """复制整个目录（递归）。"""
    shutil.copytree(src, dst)


# ---------- 练习 2：注册与登录（用户信息保存在 users.txt） ----------
def load_users(users_file: Path) -> dict[str, str]:
    """读取用户文件，返回 {用户名: 密码}。文件不存在时返回空字典。"""
    if not users_file.exists():
        return {}
    users: dict[str, str] = {}
    with open(users_file, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or ":" not in line:
                continue
            username, password = line.split(":", 1)
            users[username] = password
    return users


def register(users_file: Path, username: str, password: str) -> str:
    """注册新用户：用户名已存在则注册失败。"""
    users = load_users(users_file)
    if username in users:
        return f"注册失败：用户名「{username}」已存在"
    if len(password) < 6:
        return "注册失败：密码至少 6 位"
    with open(users_file, "a", encoding="utf-8") as f:
        f.write(f"{username}:{password}\n")
    return f"注册成功：{username}"


def login(users_file: Path, username: str, password: str) -> str:
    """登录校验。"""
    users = load_users(users_file)
    if username not in users:
        return f"登录失败：用户「{username}」不存在"
    if users[username] != password:
        return f"登录失败：用户「{username}」密码错误"
    return f"登录成功：欢迎你，{username}！"


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)

        # 练习 1：把 data 目录复制一份，再复制其中的 sample.txt
        backup_dir = tmp_path / "data_backup"
        copy_tree(DATA_DIR, backup_dir)
        print("复制目录后的内容：", sorted(p.name for p in backup_dir.iterdir()))

        single_copy = tmp_path / "single" / "sample_copy.txt"
        copy_file(DATA_DIR / "sample.txt", single_copy)
        print("复制单个文件：", single_copy.exists(), "大小：", single_copy.stat().st_size)

        # 练习 2：注册 + 登录
        users_file = tmp_path / "users.txt"
        print(register(users_file, "张三", "123456"))
        print(register(users_file, "张三", "654321"))   # 重复注册
        print(register(users_file, "李四", "abc"))      # 密码太短
        print(register(users_file, "李四", "abc123"))
        print("用户文件内容：", repr(users_file.read_text(encoding="utf-8")))

        print(login(users_file, "张三", "123456"))
        print(login(users_file, "张三", "000000"))
        print(login(users_file, "王五", "123456"))


if __name__ == "__main__":
    main()
