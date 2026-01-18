import os
from flask import Flask, request, jsonify, url_for
from flask_migrate import Migrate
from flask_swagger import swagger
from flask_cors import CORS
from utils import APIException, generate_sitemap
from admin import setup_admin
from sqlalchemy import select
from models import db, User, Character, Planet, FavoriteCharacter, FavoritePlanet

app = Flask(__name__)
app.url_map.strict_slashes = False

db_url = os.getenv("DATABASE_URL")
if db_url is not None:
    app.config['SQLALCHEMY_DATABASE_URI'] = db_url.replace(
        "postgres://", "postgresql://")
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:////tmp/test.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

MIGRATE = Migrate(app, db)
db.init_app(app)
CORS(app)
setup_admin(app)

# Handle/serialize errors like a JSON object


@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code

# ENDPOINTS DE USUARIOS


@app.route('/users', methods=['GET'])  # Hecho
def get_users():
    all_users = db.session.execute(select(User)).scalars().all()
    result = list(map(lambda user: user.serialize(), all_users))

    return jsonify(result), 200


@app.route('/users', methods=['POST'])  # Hecho
def post_users():
    request_body = request.json
    if request_body is None:
        return jsonify({"msg": "Necesitas ingresar los datos en el body"}), 400
    if 'user_name' not in request_body:
        return jsonify({"msg": "Es necesario especificar un user_name"}), 400
    if 'email' not in request_body:
        return jsonify({"msg": "Es necesario especificar un email"}), 400
    if 'password' not in request_body:
        return jsonify({"msg": "Necesitas crear una constraseña"}), 400

    user = User(user_name=request_body['user_name'], email=request_body['email'],
                password=request_body['password'], is_active=True)
    db.session.add(user)
    db.session.commit()

    return jsonify({"msg": f"Usuario {user.user_name} creado con exito", "user": user.serialize()}), 201


@app.route('/users/<int:user_id>', methods=['GET'])  # Hehco
def get_single_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        return jsonify({"msg": "Usuario no encontrado"}), 404

    return jsonify({"msg": f"Datos de {user.user_name}:", "user": user.serialize()}), 200


@app.route('/users/<int:user_id>', methods=['PUT'])  # Hecho
def put_user(user_id):
    user = db.session.get(User, user_id)
    request_body = request.json
    if user is None:
        return jsonify({"msg": "Usuario no encontrado"}), 400
    if "user_name" in request_body:
        user.user_name = request_body["user_name"]
    if "email" in request_body:
        user.email = request_body["email"]
    if "password" in request_body:
        user.password = request_body["password"]
    db.session.commit()

    return jsonify({"msg": f"Usuario {user.user_name} editado con exito", "user": user.serialize()}), 200


@app.route('/users/<int:user_id>', methods=['DELETE'])  # Hecho
def delete_user(user_id):
    user = db.session.get(User, user_id)
    if not user:
        return jsonify({"msg": "Usuario no encontrado"}), 404

    db.session.delete(user)
    db.session.commit()

    return jsonify({"msg": "Usuario eliminado con éxito"}), 200


# ENDPOINTS DE PLANETAS
@app.route('/planets', methods=['GET'])  # Hecho
def get_planets():
    all_planets = db.session.execute(select(Planet)).scalars().all()
    result = list(map(lambda planet: planet.serialize(), all_planets))

    return jsonify(result), 200


@app.route('/planets', methods=['POST'])  # Hecho
def post_planets():
    request_body = request.json
    if request_body is None:
        return jsonify({"msg": "Necesitas ingresar un body"}), 400
    if 'name' not in request_body:
        return jsonify({"msg": "Necesitas especificar un nombre"}), 400
    if 'climate' not in request_body:
        return jsonify({"msg": "Necesitas especificar el clima"}), 400
    if 'rotation_period' not in request_body:
        return jsonify({"msg": "Necesitas especificar un periodo de rotacion"}), 400

    planet = Planet(name=request_body['name'], climate=request_body['climate'],
                    rotation_period=request_body['rotation_period'])
    db.session.add(planet)
    db.session.commit()

    return jsonify({"msg": f"Planeta {planet.name} creado con exito", "planet": planet.serialize()}), 201


@app.route('/planets/<int:planet_id>', methods=['GET'])  # Hehco
def get_single_planet(planet_id):
    planet = db.session.execute(select(Planet).where(
        Planet.id == planet_id)).scalar_one_or_none()

    if not planet:
        return jsonify({"msg": "Planeta no encontrado"}), 404

    return jsonify(planet.serialize()), 200


@app.route('/planets/<int:planet_id>', methods=['PUT'])  # Hecho
def put_planet(planet_id):
    planet = db.session.get(Planet, planet_id)
    request_body = request.json
    if planet is None:
        return jsonify({"msg": "Planeta no encontrado"}), 400
    if "name" in request_body:
        planet.name = request_body["name"]
    if "gravity" in request_body:
        planet.gravity = request_body["gravity"]
    if "climate" in request_body:
        planet.climate = request_body["climate"]
    if "rotation_period" in request_body:
        planet.rotation_period = request_body["rotation_period"]
    db.session.commit()

    return jsonify({"msg": f"Planeta {planet.name} editado con exito", "planet": planet.serialize()}), 200


@app.route('/planets/<int:planet_id>', methods=['DELETE'])  # Hecho
def delete_planet(planet_id):
    planet = db.session.get(Planet, planet_id)
    if not planet:
        return jsonify({"msg": "Planeta no encontrado"}), 404
    db.session.delete(planet)
    db.session.commit()

    return jsonify({"msg": "Planeta eliminado con éxito"}), 200

# ENDPOINTS DE PERSONAJES


@app.route('/people', methods=['GET'])  # Hecho
def get_characters():
    all_characters = db.session.execute(select(Character)).scalars().all()
    result = list(map(lambda character: character.serialize(), all_characters))

    return jsonify(result), 200


@app.route('/people', methods=['POST'])  # Hecho
def post_characters():
    request_body = request.json
    if request_body is None:
        return jsonify({"msg": "Necesitas ingresar un body"}), 400
    if "name" not in request_body:
        return jsonify({"msg": "Necesitas especificar un nombre"}), 400
    if "origin_planet_id" not in request_body:
        return jsonify({"msg": "Falta origin_planet_id"}), 400

    planet = db.session.get(Planet, request_body["origin_planet_id"])
    if not planet:
        return jsonify({"msg": "Planeta no encontrado"}), 404

    character = Character(
        name=request_body["name"],
        origin_planet_id=request_body["origin_planet_id"]
    )
    db.session.add(character)
    db.session.commit()
    return jsonify({"msg": f"Personaje {character.name} creado con exito", "character": character.serialize()}), 201


@app.route('/people/<int:character_id>', methods=['GET'])  # Hehco
def get_single_character(character_id):
    character = db.session.execute(select(Character).where(
        Character.id == character_id)).scalar_one_or_none()
    if not character:
        return jsonify({"msg": "Personaje no encontrado"}), 404

    return jsonify(character.serialize()), 200


@app.route('/people/<int:character_id>', methods=['PUT'])  # Hecho
def put_character(character_id):
    character = db.session.get(Character, character_id)
    request_body = request.json
    if character is None:
        return 'Personaje no encontrado', 400
    if "name" in request_body:
        character.name = request_body["name"]
    if "origin_planet_id" in request_body:
        character.origin_planet_id = request_body["origin_planet_id"]

    db.session.commit()

    return jsonify({"msg": f"Personaje {character.name} editado con exito", "character": character.serialize()}), 200


@app.route('/people/<int:character_id>', methods=['DELETE'])  # Hecho
def delete_character(character_id):
    character = db.session.get(Character, character_id)
    if not character:
        return jsonify({"msg": "Personaje no encontrado"}), 404

    db.session.delete(character)
    db.session.commit()

    return jsonify({"msg": "Personaje eliminado con éxito"}), 200

# ENDPOINTS DE FAVORITOS


@app.route('/users/<int:user_id>/favorites', methods=['GET'])
def get_user_favorites(user_id):
    user = db.session.get(User, user_id)
    if not user:
        return jsonify({"msg": "Usuario no encontrado"}), 404

    favorite_planets = db.session.execute(
        select(FavoritePlanet).where(FavoritePlanet.user_id == user_id)
    ).scalars().all()

    favorite_characters = db.session.execute(
        select(FavoriteCharacter).where(FavoriteCharacter.user_id == user_id)
    ).scalars().all()

    return jsonify({
        "user_name": user.user_name,
        "favorite_planets": list(map(lambda favorite_planets: favorite_planets.serialize(), favorite_planets)),
        "favorite_characters": list(map(lambda favorite_characters: favorite_characters.serialize(), favorite_characters))
    }), 200


@app.route('/favorite/planet', methods=['POST'])
def post_favorite_planet():
    request_body = request.json
    user_id = request_body.get("user_id")
    planet_id = request_body.get("planet_id")

    if not user_id or not planet_id:
        return jsonify({"msg": "Debes enviar user_id y planet_id"}), 400

    user = db.session.get(User, user_id)
    planet = db.session.get(Planet, planet_id)
    if not user or not planet:
        return jsonify({"msg": "Usuario o planeta no encontrados"}), 404

    favorite = FavoritePlanet(user_id=user_id, planet_id=planet_id)
    db.session.add(favorite)
    db.session.commit()

    return jsonify({"msg": f"Planeta {planet.name} agregado a favoritos de {user.user_name}"}), 201


@app.route('/favorite/people', methods=['POST'])
def post_favorite_character():
    request_body = request.json
    user_id = request_body.get("user_id")
    character_id = request_body.get("character_id")

    if not user_id or not character_id:
        return jsonify({"msg": "Debes enviar user_id y character_id"}), 400

    user = db.session.get(User, user_id)
    character = db.session.get(Character, character_id)
    if not user or not character:
        return jsonify({"msg": "Usuario o personaje no encontrado"}), 404

    favorite = FavoriteCharacter(user_id=user_id, character_id=character_id)
    db.session.add(favorite)
    db.session.commit()

    return jsonify({"msg": f"Personaje {character.name} agregado a favoritos de {user.user_name}"}), 201


@app.route('/favorite/planet', methods=['DELETE'])
def delete_favorite_planet():
    request_body = request.json
    user_id = request_body.get("user_id")
    planet_id = request_body.get("planet_id")

    if not user_id or not planet_id:
        return jsonify({"msg": "Debes enviar user_id y planet_id"}), 400

    favorite = db.session.execute(
        select(FavoritePlanet).where(FavoritePlanet.user_id ==
                                     user_id, FavoritePlanet.planet_id == planet_id)
    ).scalar_one_or_none()

    if not favorite:
        return jsonify({"msg": "Favorito no encontrado"}), 404

    db.session.delete(favorite)
    db.session.commit()

    return jsonify({"msg": "Planeta eliminado de favoritos"}), 200


@app.route('/favorite/people', methods=['DELETE'])
def delete_favorite_character():
    request_body = request.json
    user_id = request_body.get("user_id")
    character_id = request_body.get("character_id")

    if not user_id or not character_id:
        return jsonify({"msg": "Debes enviar user_id y character_id"}), 400

    favorite = db.session.execute(
        select(FavoriteCharacter).where(FavoriteCharacter.user_id ==
                                        user_id, FavoriteCharacter.character_id == character_id)
    ).scalar_one_or_none()

    if not favorite:
        return jsonify({"msg": "Favorito no encontrado"}), 404

    db.session.delete(favorite)
    db.session.commit()

    return jsonify({"msg": "Personaje eliminado de favoritos"}), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)
