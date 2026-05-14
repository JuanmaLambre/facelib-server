# Acceso y manipulación de MongoDB

## Conectarse

### Con Docker (recomendado durante desarrollo)

```bash
docker-compose exec mongo mongosh
```

### Sin Docker (MongoDB corriendo localmente)

```bash
mongosh
```

Una vez dentro, seleccioná la base de datos del proyecto (definida por la env var `DATABASE_NAME`):

```js
use facelib
```

---

## Consultar datos

Listar todos los documentos de una colección (sin los bytes de la foto):

```js
db.photos.find({}, { data: 0 });
```

Buscar por filename:

```js
db.photos.findOne({ filename: "foto.jpg" });
```

Contar documentos:

```js
db.photos.countDocuments();
```

Ver todas las colecciones disponibles:

```js
show collections
```

---

## Modificar datos

Actualizar un campo:

```js
db.photos.updateOne({ filename: "foto.jpg" }, { $set: { filename: "nuevo-nombre.jpg" } });
```

Eliminar un documento:

```js
db.photos.deleteOne({ filename: "foto.jpg" });
```

Vaciar una colección:

```js
db.photos.deleteMany({});
```

---

## GUI: MongoDB Compass

Para explorar la base visualmente, instalá [MongoDB Compass](https://www.mongodb.com/try/download/compass) y conectate con:

```
mongodb://localhost:27017
```

Permite navegar colecciones, ver documentos, correr queries y exportar datos sin usar la terminal.
