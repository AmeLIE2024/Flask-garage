from flask import Flask, jsonify, request
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__)


def get_connection():
    return psycopg2.connect(
        host='localhost',
        database='flask_garage',
        user='garadm7841',
        password='SP7c3$@uwL84jmSEoP3',
        port=5432,
        cursor_factory=RealDictCursor
    )
@app.route('/')
def index():
    return 'Bienvenue dans mon API Flask'


## READ
# Récupérer toutes les voitures
@app.route('/cars', methods=['GET'])
def get_car_list():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM car ORDER BY car_id')
    cars = cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify(cars)

# Récupérer une voiture par son id
@app.route('/cars/<int:id>', methods=['GET'])
def get_car(id):
    connection = get_connection()
    cursor = connection.cursor()


    cursor.execute('SELECT * FROM car WHERE car_id = %s', (id,))
    car = cursor.fetchone()

    cursor.close()
    connection.close()

    if car:
        return jsonify(car)
    else:
        return 'Voiture non trouvée', 404

@app.route('/cars/brand/<string:marque>', methods=['GET'])
def get_cars_marque(marque):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute('SELECT * FROM car WHERE brand = %s', (marque,))
    car=cursor.fetchall()

    cursor.close()
    connection.close()

    if car:
        return jsonify(car)
    else:
        return 'Aucune voiture de cette marque', 404

## CREATE
@app.route('/cars', methods=['POST'])
def add_car():
    data = request.get_json()

    brand = data['brand']
    model = data['model']

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        'INSERT INTO car (brand, model) VALUES (%s, %s) RETURNING *',
        (brand, model)
    )

    car = cursor.fetchone()

    connection.commit()

    cursor.close()
    connection.close()

    return jsonify(car), 201


## UPDATE
@app.route('/cars/<int:id>', methods=['PUT'])
def update_car(id):
    data = request.get_json()

    brand = data['brand']
    model = data['model']

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        'UPDATE car SET brand = %s, model = %s WHERE car_id = %s RETURNING *',
        (brand, model, id)
    )

    car = cursor.fetchone()

    connection.commit()

    cursor.close()
    connection.close()

    if car:
        return jsonify(car), 200
    else:
        return 'Voiture non trouvée', 404


## DELETE
@app.route('/cars/<int:id>', methods=['DELETE'])
def delete_car(id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        'DELETE FROM car WHERE car_id = %s RETURNING *',
        (id,)
    )

    car = cursor.fetchone()

    connection.commit()

    cursor.close()
    connection.close()

    if car:
        return 'Voiture supprimée', 200
    else:
        return 'Voiture non trouvée', 404