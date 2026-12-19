# TokenGuardian · 离线 2FA 验证器

基于 PySide6 的 Windows 桌面应用，用于离线生成 TOTP / HOTP 两步验证码。所有密钥都使用主密码派生的密钥加密后保存在本地 SQLite 数据库中，不依赖联网或云端账户。

## 功能特点

- **TOTP / HOTP**：支持基于时间（默认 30 秒）和基于计数器两种一次性密码算法。
- **本地加密存储**：主密码通过 PBKDF2 派生密钥，密钥数据使用对称加密保存到 `secure_totp_secrets.db`。
- **完全离线**：不联网、不上传密钥。
- **多版本 Windows 支持**：发布工作流同时提供 Windows 7（Python 3.8）与 Windows 10/11（Python 3.11）构建。

> 主密码无法找回，请务必牢记；忘记主密码将无法解密已保存的 2FA 密钥。

## 环境要求

- Python 3.8 及以上
- 依赖：`PySide6`、`cryptography`（见 `requirements.txt`）

## 安装与运行

```bash
pip install -r requirements.txt
python -m token_guardian.main
```

启动后按提示输入主密码即可进入管理器。

## 项目结构

| 路径 | 说明 |
|---|---|
| `token_guardian/core/otp.py` | TOTP / HOTP 算法实现 |
| `token_guardian/core/storage.py` | 主密码加密与秘密存储 |
| `token_guardian/gui/main_window.py` | 图形界面 |
| `token_guardian/main.py` | 程序入口 |
| `docs/` | TOTP / HOTP 算法与实现说明 |

算法原理文档：

- [TOTP 算法与实现解析](docs/TOTP%20算法与实现解析.md)
- [HOTP 算法与实现解析](docs/HOTP%20算法与实现解析.md)

## 自行打包

发布工作流 `.github/workflows/release.yml` 使用 PyInstaller 分别构建：

- Windows 7：Python 3.8 + PySide6
- Windows 10/11：Python 3.11 + PySide6

```bash
pip install pyinstaller -r requirements.txt
pyinstaller --name TokenGuardian --onefile --windowed --icon="token_guardian/icon.ico" --add-data="assets;assets" token_guardian/main.py
```

## 许可证

详见 [LICENSE](LICENSE)。

## 相关链接

- 本仓库：<https://github.com/Opivern/TokenGuardian>
- [Opivern 项目索引](https://github.com/Opivern/Index)
