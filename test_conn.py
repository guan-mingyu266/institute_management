"""Test openGauss connection - try sslmode=disable"""
import psycopg2

try:
    conn = psycopg2.connect(
        host='127.0.0.1',
        port=26000,
        user='django_admin',
        password='Django123!',
        dbname='lab1_db3',
        connect_timeout=5,
        sslmode='disable',
    )
    cur = conn.cursor()
    cur.execute("SELECT current_user, version();")
    row = cur.fetchone()
    print(f"✅ 连接成功！用户: {row[0]}")
    print(f"   版本: {row[1]}")
    cur.close()
    conn.close()
except Exception as e:
    print(f"❌ sslmode=disable 失败: {e}")
    # Try omm user
    try:
        conn = psycopg2.connect(
            host='127.0.0.1',
            port=26000,
            user='omm',
            dbname='lab1_db3',
            connect_timeout=5,
            sslmode='disable',
        )
        cur = conn.cursor()
        cur.execute("SELECT current_user, version();")
        row = cur.fetchone()
        print(f"✅ 用 omm 用户连接成功！{row[0]}")
        cur.close()
        conn.close()
    except Exception as e2:
        print(f"❌ omm 也失败: {e2}")
