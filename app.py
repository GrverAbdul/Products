#GROVER ABDUL MAMANI SANGA

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# CONFIGURACION BD
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///products.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# MODELO
class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"<Product {self.name}>"

# CREAR BD
def init_db():
    with app.app_context():
        db.create_all()
        print("BASE DE DATOS CREADA")

def insert_products():
    with app.app_context():

        product1 = Product(
            name="Laptop",
            price=3500.50,
            stock=5
        )

        product2 = Product(
            name="Mouse",
            price=120,
            stock=10
        )

        db.session.add(product1)
        db.session.add(product2)

        db.session.commit()

        print("PRODUCTOS INSERTADOS")

if __name__ == "__main__":
    init_db()
    insert_products()