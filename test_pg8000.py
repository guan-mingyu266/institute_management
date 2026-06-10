"""Test with pg8000 instead of psycopg2"""
try:
    import pg8000
    print(f"pg8000 version: {pg8000.__version__}")
except ImportError:
    print("pg8000 not installed")
    exit(1)

try:
    conn = pg8000.connect(
        host='127.0.0.1',
        port=26000,
        user='django_admin',
        password='Django123!',
        database='lab1_db3',
        timeout=5,
    )
    cur = conn.cursor()
    cur.execute("SELECT current_user, version();")
    row = cur.fetchone()
    print(f"✅ 连接成功！用户: {row[0]}")
    print(f"   版本: {row[1]}")
    cur.close()
    conn.close()
except Exception as e:
    print(f"❌ 失败: {type(e).__name__}: {e}")
