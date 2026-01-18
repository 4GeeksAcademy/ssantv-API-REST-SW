# 🌌 StarWars Blog API

REST API for managing users, planets, characters, and favorites.  
Built with **Flask** and **SQLAlchemy**.

---

## User Endpoints

| Method | URL                | Body                                                                           | Description                  |
| ------ | ------------------ | ------------------------------------------------------------------------------ | ---------------------------- |
| GET    | `/users`           | -                                                                              | List all users               |
| POST   | `/users`           | `{ “user_name”: “Name”, “email”: “correo@mail.com”, ‘password’: “password” }`  | Create a new user            |
| GET    | `/users/<user_id>` | -                                                                              | Get data for a specific user |
| PUT    | `/users/<user_id>` | `{ “user_name”: “NewName”, “email”: “nuevo@mail.com”, ‘password’: “newPass” }` | Update a user                |
| DELETE | `/users/<user_id>` | -                                                                              | Delete a user                |

---

## Planets Endpoints

| Method | URL                    | Body                                                                            | Description         |
| ------ | ---------------------- | ------------------------------------------------------------------------------- | ------------------- |
| GET    | `/planets`             | -                                                                               | List all planets    |
| POST   | `/planets`             | `{ “name”: “Name”, “gravity”: 1, “climate”: ‘climate’, “rotation_period”: 23 }` | Create a new planet |
| GET    | `/planets/<planet_id>` | -                                                                               | Get a planet        |
| PUT    | `/planets/<planet_id>` | `{ “name”: “NewName”, “gravity”: 1, ‘climate’: “newClimate” }`                  | Update a planet     |
| DELETE | `/planets/<planet_id>` | -                                                                               | Delete a planet     |

---

## Character Endpoints

| Method | URL                      | Body                                           | Description         |
| ------ | ------------------------ | ---------------------------------------------- | ------------------- |
| GET    | `/people`                | -                                              | List all characters |
| POST   | `/people`                | `{ “name”: “Name,” “origin_planet_id”: 1 }`    | Create a character  |
| GET    | `/people/<character_id>` | -                                              | Get a character     |
| PUT    | `/people/<character_id>` | `{ “name”: ‘NewName’, “origin_planet_id”: 1 }` | Update a character  |
| DELETE | `/people/<character_id>` | -                                              | Delete a character  |

---

## Favorites Endpoints

| Method | URL                          | Body                                  | Description                       |
| ------ | ---------------------------- | ------------------------------------- | --------------------------------- |
| GET    | `/users/<user_id>/favorites` | -                                     | List a user's favorites           |
| POST   | `/favorite/planet`           | `{ “user_id”: 1, “planet_id”: 2 }`    | Add a planet to favorites         |
| POST   | `/favorite/people`           | `{ ‘user_id’: 1, “character_id”: 3 }` | Add a character to favorites      |
| DELETE | `/favorite/planet`           | `{ “user_id”: 1, “planet_id”: 2 }`    | Remove a planet from favorites    |
| DELETE | `/favorite/people`           | `{ ‘user_id’: 1, “character_id”: 3 }` | Remove a character from favorites |

---

## Improvements

- Return names in favorites instead of just IDs:
  Currently, favorite_planets and favorite_characters only return IDs.
- Avoid duplicates in favorites by checking if it already exists before creating it again.
