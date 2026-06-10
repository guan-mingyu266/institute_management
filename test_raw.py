"""Raw socket test - see if openGauss sends anything"""
import socket

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)
    s.connect(('127.0.0.1', 26000))
    print("✅ TCP 连接成功!")
    # Try to receive the initial greeting from openGauss
    data = s.recv(1024)
    print(f"收到 {len(data)} 字节: {data[:100]}")
    s.close()
except socket.timeout:
    print("❌ 连接后无响应 (timeout)")
except ConnectionRefusedError:
    print("❌ 连接被拒绝")
except ConnectionResetError as e:
    print(f"❌ 连接被重置: {e}")
except Exception as e:
    print(f"❌ 错误: {type(e).__name__}: {e}")
