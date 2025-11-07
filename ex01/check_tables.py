from sqlalchemy import inspect
from models import get_engine

def check_tables():
    engine = get_engine()
    inspector = inspect(engine)

    print("🔍 Verificando tabelas existentes no banco de dados...")

    tables = inspector.get_table_names()

    if not tables:
        print("⚠️ Nenhuma tabela encontrada no banco de dados.")
    else:
        print(f"✅ Qtd Tabelas encontradas = {len(tables)}:")
        print("   Nomes das bases abaixo:")
        for t in tables:
            print(f"   • {t}")

if __name__ == "__main__":
    check_tables()