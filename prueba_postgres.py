from sqlalchemy import create_engine, text

# Cadena de conexión
engine = create_engine(
    "postgresql+psycopg2://dataeng:dataeng123@localhost:5432/inventarios"
)

# Probar conexión
try:
    with engine.connect() as conn:
        result = conn.execute(text("SELECT version()"))
        version = result.fetchone()[0]
        print("Conexion exitosa!")
        print(f"PostgreSQL version: {version}")
except Exception as e:
    print(f"Error de conexion: {e}")
    
'''
Ejecuta con `F5`. Debes ver:

Conexion exitosa!
PostgreSQL version: PostgreSQL 15.x on x86_64...
'''
