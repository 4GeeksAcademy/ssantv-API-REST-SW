# 🌌 StarWars Blog API

API REST para gestionar usuarios, planetas, personajes y favoritos.  
Construida con **Flask** y **SQLAlchemy**.

---

## Endpoints de Usuarios

| Método | URL                | Body                                                                                 | Descripción                            |
| ------ | ------------------ | ------------------------------------------------------------------------------------ | -------------------------------------- |
| GET    | `/users`           | -                                                                                    | Listar todos los usuarios              |
| POST   | `/users`           | `{ "user_name": "Nombre", "email": "correo@mail.com", "password": "contraseña" }`    | Crear un nuevo usuario                 |
| GET    | `/users/<user_id>` | -                                                                                    | Obtener datos de un usuario específico |
| PUT    | `/users/<user_id>` | `{ "user_name": "NuevoNombre", "email": "nuevo@mail.com", "password": "nuevaPass" }` | Actualizar un usuario                  |
| DELETE | `/users/<user_id>` | -                                                                                    | Eliminar un usuario                    |

---

## Endpoints de Planetas

| Método | URL                    | Body                                                                            | Descripción               |
| ------ | ---------------------- | ------------------------------------------------------------------------------- | ------------------------- |
| GET    | `/planets`             | -                                                                               | Listar todos los planetas |
| POST   | `/planets`             | `{ "name": "Nombre", "gravity": 1, "climate": "clima", "rotation_period": 23 }` | Crear un nuevo planeta    |
| GET    | `/planets/<planet_id>` | -                                                                               | Obtener un planeta        |
| PUT    | `/planets/<planet_id>` | `{ "name": "NuevoNombre", "gravity": 1, "climate": "nuevoClima" }`              | Actualizar un planeta     |
| DELETE | `/planets/<planet_id>` | -                                                                               | Eliminar un planeta       |

---

## Endpoints de Personajes

| Método | URL                      | Body                                               | Descripción                 |
| ------ | ------------------------ | -------------------------------------------------- | --------------------------- |
| GET    | `/people`                | -                                                  | Listar todos los personajes |
| POST   | `/people`                | `{ "name": "Nombre", "origin_planet_id": 1 }`      | Crear un personaje          |
| GET    | `/people/<character_id>` | -                                                  | Obtener un personaje        |
| PUT    | `/people/<character_id>` | `{ "name": "NuevoNombre", "origin_planet_id": 1 }` | Actualizar un personaje     |
| DELETE | `/people/<character_id>` | -                                                  | Eliminar un personaje       |

---

## Endpoints de Favoritos

| Método | URL                          | Body                                  | Descripción                        |
| ------ | ---------------------------- | ------------------------------------- | ---------------------------------- |
| GET    | `/users/<user_id>/favorites` | -                                     | Listar favoritos de un usuario     |
| POST   | `/favorite/planet`           | `{ "user_id": 1, "planet_id": 2 }`    | Agregar un planeta a favoritos     |
| POST   | `/favorite/people`           | `{ "user_id": 1, "character_id": 3 }` | Agregar un personaje a favoritos   |
| DELETE | `/favorite/planet`           | `{ "user_id": 1, "planet_id": 2 }`    | Eliminar un planeta de favoritos   |
| DELETE | `/favorite/people`           | `{ "user_id": 1, "character_id": 3 }` | Eliminar un personaje de favoritos |

---

## Mejoras

- Devolver nombres en favoritos en lugar de solo IDs:
  Actualmente favorite_planets y favorite_characters devuelven solo los IDs.

- Evitar duplicados en favoritos, comprobando si ya existe antes de crearlo de nuevo.
