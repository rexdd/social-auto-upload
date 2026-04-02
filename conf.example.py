from pathlib import Path

BASE_DIR = Path(__file__).parent.resolve()
XHS_SERVER = "http://127.0.0.1:11901"  # only used by xhs-related flows
LOCAL_CHROME_PATH = ""  # optional, e.g. C:/Program Files/Google/Chrome/Application/chrome.exe
LOCAL_CHROME_HEADLESS = True  # default headless behavior for uploader/examples

# 安全配置
# SECRET_KEY: 用于 session 和 CSRF token 的加密签名，生产环境应使用环境变量或 secrets.token_hex(32) 生成
SECRET_KEY = "change-this-to-a-random-secret-key-in-production"

# DEBUG_MODE: 调试模式，生产环境必须设置为 False
DEBUG_MODE = False

# ALLOWED_HOSTS: 允许访问的主机列表（预留，可用于后续实现主机验证）
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

# CORS_ORIGINS: 允许的跨域来源列表，生产环境应明确指定前端地址
# 示例：["https://yourdomain.com", "https://app.yourdomain.com"]
# 设置为 None 或空列表表示允许所有来源（不推荐生产环境使用）
CORS_ORIGINS = None  # 或者设置为 ["http://localhost:5173", "http://localhost:3000"]
