# facelib-server

Servidor de reconocimiento facial para alumnos de la FIUBA.

## Stack

- **FastAPI** — framework web
- **motor** — driver async para MongoDB
- **face_recognition** — detección de caras
- **MongoDB** — almacenamiento
- **Docker + docker-compose** — entorno de desarrollo y deploy
- **uv** — gestión de dependencias

Requisitos:

- Docker y docker-compose

## Correr el proyecto

```bash
docker-compose build
docker-compose up
```

El servidor queda disponible en `http://localhost:8000`.  
Documentación interactiva: `http://localhost:8000/docs`.

## Variables de entorno

| Variable               | Default                     | Descripción                                    |
| ---------------------- | --------------------------- | ---------------------------------------------- |
| `MONGODB_URL`          | `mongodb://localhost:27017` | URL de conexión a MongoDB                      |
| `DATABASE_NAME`        | `facelib`                   | Nombre de la base de datos                     |
| `ENV`                  | `development`               | Entorno                                        |
| `GOOGLE_CLIENT_ID`     | —                           | Client ID de OAuth2 (Google Cloud Console)     |
| `GOOGLE_CLIENT_SECRET` | —                           | Client Secret de OAuth2 (Google Cloud Console) |

Para configurar el proyecto creá un archivo `.env`

## Correr los tests

```bash
docker-compose exec api uv run pytest
```

Para correr los tests localmente sin Docker, instalar dependencias con `uv sync` y luego `uv run pytest`.
