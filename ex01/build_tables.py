from models import Base, get_engine
""" Conexão com o banco de dados e criação das bases caso não exista. """
def build_tables():
    engine = get_engine()
    print("Conectando ao banco de dados...")
    Base.metadata.create_all(engine)
    print("Tabelas criadas (se não existiam).")

if __name__ == "__main__":
    build_tables()
